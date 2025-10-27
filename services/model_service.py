import os
from pathlib import Path
from typing import Optional
from llama_cpp import Llama
import httpx
import json
from datetime import datetime


class ModelService:
    def __init__(self):
        self.model: Optional[Llama] = None
        self.model_name = "phi-3-mini-4k-instruct"
        self.model_dir = Path("models")
        self.model_path = self.model_dir / "phi-3-mini-4k-instruct-q4.gguf"
        self.finetuned_model_path = self.model_dir / "phi-3-health-finetuned-q4.gguf"
        self.model_url = "https://huggingface.co/microsoft/Phi-3-mini-4k-instruct-gguf/resolve/main/Phi-3-mini-4k-instruct-q4.gguf"
        self.model_cache_file = self.model_dir / "model_cache.json"
        
        self.model_dir.mkdir(exist_ok=True)
    
    def _load_model_cache(self) -> dict:
        """Load model cache to track downloaded models and avoid re-downloading"""
        if self.model_cache_file.exists():
            with open(self.model_cache_file, 'r') as f:
                return json.load(f)
        return {}
    
    def _save_model_cache(self, cache_data: dict):
        """Save model cache information"""
        with open(self.model_cache_file, 'w') as f:
            json.dump(cache_data, f, indent=2)
    
    def _get_model_to_load(self) -> Path:
        """Determine which model to load - prefer fine-tuned if available"""
        if self.finetuned_model_path.exists():
            print(f"Found fine-tuned model at {self.finetuned_model_path}")
            return self.finetuned_model_path
        elif self.model_path.exists():
            print(f"Using base model at {self.model_path}")
            return self.model_path
        else:
            return self.model_path

    def is_loaded(self) -> bool:
        return self.model is not None

    async def download_model(self):
        """Download model only if not already cached"""
        cache = self._load_model_cache()
        
        if self.model_path.exists():
            file_size = self.model_path.stat().st_size
            cached_size = cache.get(str(self.model_path), {}).get('size', 0)
            
            if file_size == cached_size and file_size > 0:
                print(f"✓ Model already exists at {self.model_path} (cached)")
                return
            else:
                print(f"Model file exists but may be incomplete, re-downloading...")

        print(f"Downloading Phi-3 GGUF model from Hugging Face...")
        print(f"Source: {self.model_url}")
        print("This may take 5-15 minutes depending on your connection...")

        try:
            async with httpx.AsyncClient(timeout=None, follow_redirects=True) as client:
                async with client.stream("GET", self.model_url) as response:
                    response.raise_for_status()
                    total_size = int(response.headers.get("content-length", 0))
                    downloaded = 0

                    with open(self.model_path, "wb") as f:
                        async for chunk in response.aiter_bytes(chunk_size=1024*1024):  # 1MB chunks
                            f.write(chunk)
                            downloaded += len(chunk)
                            if total_size > 0:
                                progress = (downloaded / total_size) * 100
                                mb_downloaded = downloaded / (1024*1024)
                                mb_total = total_size / (1024*1024)
                                print(f"Downloaded: {progress:.1f}% ({mb_downloaded:.1f}/{mb_total:.1f} MB)", end="\r")

            # Update cache
            cache[str(self.model_path)] = {
                'size': self.model_path.stat().st_size,
                'downloaded_at': datetime.now().isoformat(),
                'url': self.model_url
            }
            self._save_model_cache(cache)
            
            print(f"\n✓ Model downloaded successfully to {self.model_path}")
        except Exception as e:
            print(f"\n✗ Error downloading model: {e}")
            if self.model_path.exists():
                self.model_path.unlink()  # Remove partial download
            raise

    async def load_model(self):
        """Load model with intelligent caching and reuse"""
        if self.is_loaded():
            print("✓ Model already loaded in memory (reusing)")
            return

        # Determine which model to load (prefer fine-tuned)
        model_to_load = self._get_model_to_load()
        
        if not model_to_load.exists():
            print("Model not found locally, downloading base model...")
            await self.download_model()
            model_to_load = self.model_path

        print(f"Loading Phi-3 model from {model_to_load.name}...")
        print("This will take 10-30 seconds...")

        try:
            # Determine optimal number of threads (use CPU cores - 1, min 2)
            import os
            n_threads = max(2, os.cpu_count() - 1) if os.cpu_count() else 4
            
            self.model = Llama(
                model_path=str(model_to_load),
                n_ctx=4096,  # Context window
                n_threads=n_threads,  # Use available CPU threads
                n_gpu_layers=0,  # Set to -1 to use GPU if available
                n_batch=512,
                verbose=False
            )

            self.model_name = model_to_load.stem
            print(f"✓ Model loaded successfully: {self.model_name}")
            print(f"  Context window: 4096 tokens")
            print(f"  Threads: {n_threads}")
            
        except Exception as e:
            print(f"✗ Error loading model: {e}")
            raise

    def generate(
        self,
        prompt: str,
        max_tokens: int = 512,
        temperature: float = 0.7,
        top_p: float = 0.9,
        stop: Optional[list] = None
    ) -> str:
        if not self.is_loaded():
            raise RuntimeError("Model not loaded")

        response = self.model(
            prompt,
            max_tokens=max_tokens,
            temperature=temperature,
            top_p=top_p,
            stop=stop or ["</s>", "User:", "\n\n\n"],
            echo=False
        )

        return response["choices"][0]["text"].strip()

    def create_health_prompt(self, user_query: str, context: Optional[dict] = None) -> str:
        system_prompt = """You are a knowledgeable health and longevity advisor. Your role is to provide evidence-based, personalized health recommendations based on current research about lifestyle factors that influence lifespan and healthspan.

Key factors to consider:
- Diet and nutrition (Mediterranean diet, caloric restriction, anti-inflammatory foods)
- Physical activity (aerobic exercise, strength training, flexibility)
- Sleep quality and duration (7-9 hours optimal)
- Stress management (meditation, social connections)
- Environmental factors (air quality, toxin exposure)
- Preventive healthcare (screenings, vaccinations)

Always provide actionable, specific advice. Be supportive and encouraging."""

        context_str = ""
        if context:
            context_str = "\n\nUser Context:\n"
            for key, value in context.items():
                context_str += f"- {key}: {value}\n"

        prompt = f"""<|system|>
{system_prompt}<|end|>
<|user|>
{context_str}

Question: {user_query}<|end|>
<|assistant|>
"""
        return prompt
