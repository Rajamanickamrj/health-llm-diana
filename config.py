"""
Configuration settings for Health LLM Diana Application
"""

import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()


class Config:
    """Application configuration"""
    
    # Application
    APP_NAME = "Health Longevity AI"
    VERSION = "1.0.0"
    DEBUG = os.getenv("DEBUG", "False").lower() == "true"
    
    # Server
    HOST = os.getenv("HOST", "0.0.0.0")
    PORT = int(os.getenv("PORT", "8000"))
    
    # Model Configuration
    MODEL_DIR = Path("models")
    BASE_MODEL_NAME = "phi-3-mini-4k-instruct-q4.gguf"
    FINETUNED_MODEL_NAME = "phi-3-health-finetuned-q4.gguf"
    
    # Model URL for download
    BASE_MODEL_URL = "https://huggingface.co/microsoft/Phi-3-mini-4k-instruct-gguf/resolve/main/Phi-3-mini-4k-instruct-q4.gguf"
    
    # LLM Parameters
    CONTEXT_WINDOW = 4096
    MAX_TOKENS = 512
    TEMPERATURE = 0.7
    TOP_P = 0.9
    
    # System Resources
    CPU_THREADS = os.cpu_count() - 1 if os.cpu_count() else 4
    USE_GPU = os.getenv("USE_GPU", "False").lower() == "true"
    GPU_LAYERS = -1 if USE_GPU else 0  # -1 = all layers on GPU
    
    # Fine-tuning
    FINE_TUNE_DIR = Path("fine_tune")
    FINE_TUNE_OUTPUT_DIR = FINE_TUNE_DIR / "outputs"
    DATASET_DIR = FINE_TUNE_DIR / "data"
    
    # Directories
    LOGS_DIR = Path("logs")
    CACHE_DIR = Path("cache")
    
    @classmethod
    def ensure_directories(cls):
        """Create necessary directories"""
        for dir_path in [
            cls.MODEL_DIR,
            cls.FINE_TUNE_OUTPUT_DIR,
            cls.DATASET_DIR,
            cls.LOGS_DIR,
            cls.CACHE_DIR
        ]:
            dir_path.mkdir(parents=True, exist_ok=True)
    
    @classmethod
    def get_model_path(cls, prefer_finetuned=True):
        """Get path to model file (prefer fine-tuned if available)"""
        finetuned_path = cls.MODEL_DIR / cls.FINETUNED_MODEL_NAME
        base_path = cls.MODEL_DIR / cls.BASE_MODEL_NAME
        
        if prefer_finetuned and finetuned_path.exists():
            return finetuned_path
        return base_path
    
    @classmethod
    def display_config(cls):
        """Display current configuration"""
        print("\n" + "="*60)
        print(f"{cls.APP_NAME} v{cls.VERSION} - Configuration")
        print("="*60)
        print(f"Server: {cls.HOST}:{cls.PORT}")
        print(f"Model Directory: {cls.MODEL_DIR}")
        print(f"Context Window: {cls.CONTEXT_WINDOW} tokens")
        print(f"CPU Threads: {cls.CPU_THREADS}")
        print(f"GPU Acceleration: {'Enabled' if cls.USE_GPU else 'Disabled'}")
        print(f"Debug Mode: {'Enabled' if cls.DEBUG else 'Disabled'}")
        print("="*60 + "\n")


# Create directories on import
Config.ensure_directories()
