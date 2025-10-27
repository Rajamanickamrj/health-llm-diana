"""
Fine-tune Phi-3 model on health and longevity dataset for local deployment

This script fine-tunes the Phi-3 model using LoRA (Low-Rank Adaptation) which is 
memory efficient and perfect for local systems. The fine-tuned model can then be
quantized to GGUF format for efficient inference with llama-cpp-python.

Usage:
    python fine_tune/fine_tune_phi3.py --dataset_path fine_tune/data/health_longevity_train.json
"""

import os
import json
import torch
from pathlib import Path
from datetime import datetime
from typing import List, Dict
from dataclasses import dataclass, field

from transformers import (
    AutoModelForCausalLM,
    AutoTokenizer,
    TrainingArguments,
    Trainer,
    DataCollatorForLanguageModeling,
)
from datasets import Dataset, load_dataset
from peft import LoraConfig, get_peft_model, prepare_model_for_kbit_training
import bitsandbytes as bnb


@dataclass
class FineTuneConfig:
    """Configuration for fine-tuning"""
    model_name: str = "microsoft/Phi-3-mini-4k-instruct"
    dataset_path: str = "fine_tune/data/health_longevity_train.json"
    output_dir: str = "fine_tune/outputs"
    max_length: int = 1024
    
    # LoRA parameters
    lora_r: int = 16
    lora_alpha: int = 32
    lora_dropout: float = 0.05
    
    # Training parameters
    num_epochs: int = 3
    batch_size: int = 2
    gradient_accumulation_steps: int = 4
    learning_rate: float = 2e-4
    warmup_steps: int = 100
    
    # System parameters
    use_4bit: bool = True  # Use 4-bit quantization for memory efficiency
    use_gpu: bool = torch.cuda.is_available()


class HealthDatasetFineTuner:
    """Fine-tune Phi-3 on health and longevity data"""
    
    def __init__(self, config: FineTuneConfig):
        self.config = config
        self.output_dir = Path(config.output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)
        
        self.tokenizer = None
        self.model = None
        self.dataset = None
    
    def load_tokenizer(self):
        """Load Phi-3 tokenizer"""
        print("Loading tokenizer...")
        self.tokenizer = AutoTokenizer.from_pretrained(
            self.config.model_name,
            trust_remote_code=True
        )
        
        # Phi-3 specific: set pad token
        if self.tokenizer.pad_token is None:
            self.tokenizer.pad_token = self.tokenizer.eos_token
        
        print(f"✓ Tokenizer loaded: {self.config.model_name}")
    
    def load_model(self):
        """Load Phi-3 model with 4-bit quantization for memory efficiency"""
        print("Loading model...")
        
        if self.config.use_4bit and self.config.use_gpu:
            # 4-bit quantization for memory efficiency on GPU
            from transformers import BitsAndBytesConfig
            
            bnb_config = BitsAndBytesConfig(
                load_in_4bit=True,
                bnb_4bit_use_double_quant=True,
                bnb_4bit_quant_type="nf4",
                bnb_4bit_compute_dtype=torch.float16
            )
            
            self.model = AutoModelForCausalLM.from_pretrained(
                self.config.model_name,
                quantization_config=bnb_config,
                device_map="auto",
                trust_remote_code=True,
            )
        else:
            # Load on CPU (slower but works without GPU)
            self.model = AutoModelForCausalLM.from_pretrained(
                self.config.model_name,
                torch_dtype=torch.float32,
                device_map="cpu",
                trust_remote_code=True,
            )
        
        print(f"✓ Model loaded on {'GPU' if self.config.use_gpu else 'CPU'}")
    
    def prepare_lora_model(self):
        """Apply LoRA adapters to the model"""
        print("Applying LoRA configuration...")
        
        # Prepare model for training
        if self.config.use_4bit:
            self.model = prepare_model_for_kbit_training(self.model)
        
        # LoRA configuration
        lora_config = LoraConfig(
            r=self.config.lora_r,
            lora_alpha=self.config.lora_alpha,
            target_modules=["qkv_proj", "o_proj", "gate_up_proj", "down_proj"],  # Phi-3 specific
            lora_dropout=self.config.lora_dropout,
            bias="none",
            task_type="CAUSAL_LM"
        )
        
        self.model = get_peft_model(self.model, lora_config)
        self.model.print_trainable_parameters()
        
        print("✓ LoRA adapters applied")
    
    def load_and_prepare_dataset(self):
        """Load health dataset and prepare for training"""
        print(f"Loading dataset from {self.config.dataset_path}...")
        
        # Load dataset
        with open(self.config.dataset_path, 'r') as f:
            data = json.load(f)
        
        # Format as Phi-3 prompt
        formatted_data = []
        for item in data:
            prompt = self._format_phi3_prompt(
                item['instruction'],
                item['input'],
                item['output']
            )
            formatted_data.append({"text": prompt})
        
        # Create HuggingFace dataset
        self.dataset = Dataset.from_list(formatted_data)
        
        # Tokenize
        def tokenize_function(examples):
            return self.tokenizer(
                examples["text"],
                truncation=True,
                max_length=self.config.max_length,
                padding="max_length",
            )
        
        self.dataset = self.dataset.map(
            tokenize_function,
            batched=True,
            remove_columns=["text"]
        )
        
        print(f"✓ Dataset loaded: {len(self.dataset)} examples")
    
    def _format_phi3_prompt(self, instruction: str, input_text: str, output: str) -> str:
        """Format data in Phi-3 prompt format"""
        return f"""<|system|>
You are a knowledgeable health and longevity advisor providing evidence-based recommendations.<|end|>
<|user|>
{instruction}

{input_text}<|end|>
<|assistant|>
{output}<|end|>"""
    
    def train(self):
        """Fine-tune the model"""
        print("Starting fine-tuning...")
        
        training_args = TrainingArguments(
            output_dir=str(self.output_dir),
            num_train_epochs=self.config.num_epochs,
            per_device_train_batch_size=self.config.batch_size,
            gradient_accumulation_steps=self.config.gradient_accumulation_steps,
            learning_rate=self.config.learning_rate,
            warmup_steps=self.config.warmup_steps,
            logging_steps=10,
            save_steps=100,
            save_total_limit=3,
            fp16=self.config.use_gpu,  # Use mixed precision on GPU
            report_to="none",  # Disable wandb/tensorboard
            remove_unused_columns=False,
        )
        
        data_collator = DataCollatorForLanguageModeling(
            tokenizer=self.tokenizer,
            mlm=False
        )
        
        trainer = Trainer(
            model=self.model,
            args=training_args,
            train_dataset=self.dataset,
            data_collator=data_collator,
        )
        
        # Train
        print("\n" + "="*50)
        print("Training started...")
        print("="*50 + "\n")
        
        trainer.train()
        
        print("\n✓ Training completed!")
        
        # Save model
        self.save_model()
    
    def save_model(self):
        """Save fine-tuned model"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        save_dir = self.output_dir / f"phi3-health-finetuned-{timestamp}"
        
        print(f"Saving model to {save_dir}...")
        
        self.model.save_pretrained(save_dir)
        self.tokenizer.save_pretrained(save_dir)
        
        print(f"✓ Model saved to {save_dir}")
        print("\nNext steps:")
        print("1. Convert to GGUF format for local inference:")
        print(f"   python fine_tune/convert_to_gguf.py --model_path {save_dir}")
        print("2. The GGUF model will be saved to models/ directory")
        print("3. Restart the FastAPI server to use the fine-tuned model")
    
    def run(self):
        """Execute complete fine-tuning pipeline"""
        print("\n" + "="*60)
        print("Phi-3 Fine-Tuning for Health & Longevity")
        print("="*60 + "\n")
        
        try:
            self.load_tokenizer()
            self.load_model()
            self.prepare_lora_model()
            self.load_and_prepare_dataset()
            self.train()
            
            print("\n" + "="*60)
            print("Fine-tuning completed successfully!")
            print("="*60 + "\n")
            
        except Exception as e:
            print(f"\n✗ Error during fine-tuning: {e}")
            raise


def main():
    """Main execution"""
    import argparse
    
    parser = argparse.ArgumentParser(description="Fine-tune Phi-3 on health data")
    parser.add_argument("--dataset_path", type=str, 
                       default="fine_tune/data/health_longevity_train.json",
                       help="Path to training dataset")
    parser.add_argument("--output_dir", type=str,
                       default="fine_tune/outputs",
                       help="Directory to save outputs")
    parser.add_argument("--epochs", type=int, default=3,
                       help="Number of training epochs")
    parser.add_argument("--batch_size", type=int, default=2,
                       help="Batch size for training")
    
    args = parser.parse_args()
    
    # Check if dataset exists
    if not Path(args.dataset_path).exists():
        print(f"✗ Dataset not found at {args.dataset_path}")
        print("\nPlease run: python fine_tune/prepare_data.py")
        return
    
    # Create config
    config = FineTuneConfig(
        dataset_path=args.dataset_path,
        output_dir=args.output_dir,
        num_epochs=args.epochs,
        batch_size=args.batch_size,
    )
    
    # Run fine-tuning
    finetuner = HealthDatasetFineTuner(config)
    finetuner.run()


if __name__ == "__main__":
    main()
