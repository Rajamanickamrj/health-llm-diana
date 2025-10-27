"""
Convert fine-tuned Phi-3 model to GGUF format for efficient local inference

GGUF (GPT-Generated Unified Format) is optimized for llama.cpp inference,
allowing efficient CPU-based inference with quantization.

Prerequisites:
    pip install llama-cpp-python[server]
    
Usage:
    python fine_tune/convert_to_gguf.py --model_path fine_tune/outputs/phi3-health-finetuned-20240101_120000
"""

import os
import sys
import shutil
import subprocess
from pathlib import Path
import argparse


class GGUFConverter:
    """Convert HuggingFace model to GGUF format"""
    
    def __init__(self, model_path: str, output_dir: str = "models"):
        self.model_path = Path(model_path)
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(exist_ok=True)
        
        self.gguf_output = self.output_dir / "phi-3-health-finetuned-q4.gguf"
    
    def check_requirements(self):
        """Check if required tools are available"""
        print("Checking requirements...")
        
        # Check if model exists
        if not self.model_path.exists():
            raise FileNotFoundError(f"Model not found at {self.model_path}")
        
        print("✓ Model found")
        
        # Check if llama.cpp conversion script exists
        llama_cpp_path = Path("llama.cpp")
        if not llama_cpp_path.exists():
            print("\n⚠ llama.cpp not found. Will provide manual instructions.")
            return False
        
        return True
    
    def convert_using_llamacpp(self):
        """Convert using llama.cpp tools"""
        print("\nConverting model to GGUF format...")
        print("This may take several minutes...")
        
        try:
            # Step 1: Convert to GGUF FP16
            print("\nStep 1: Converting to GGUF (FP16)...")
            fp16_output = self.output_dir / "phi-3-health-finetuned-fp16.gguf"
            
            cmd = [
                sys.executable,
                "llama.cpp/convert-hf-to-gguf.py",
                str(self.model_path),
                "--outfile", str(fp16_output),
                "--outtype", "f16"
            ]
            
            subprocess.run(cmd, check=True)
            print(f"✓ FP16 model created: {fp16_output}")
            
            # Step 2: Quantize to Q4_K_M (good balance of quality and size)
            print("\nStep 2: Quantizing to Q4_K_M...")
            
            cmd = [
                "llama.cpp/llama-quantize",
                str(fp16_output),
                str(self.gguf_output),
                "Q4_K_M"
            ]
            
            subprocess.run(cmd, check=True)
            print(f"✓ Quantized model created: {self.gguf_output}")
            
            # Clean up FP16 model
            if fp16_output.exists():
                fp16_output.unlink()
                print("✓ Cleaned up temporary files")
            
            print("\n" + "="*60)
            print("Conversion completed successfully!")
            print("="*60)
            print(f"\nYour fine-tuned GGUF model is ready: {self.gguf_output}")
            print("\nRestart your FastAPI server to use the new model:")
            print("  python main.py")
            
        except subprocess.CalledProcessError as e:
            print(f"\n✗ Error during conversion: {e}")
            self.print_manual_instructions()
            raise
    
    def print_manual_instructions(self):
        """Print manual conversion instructions"""
        print("\n" + "="*60)
        print("MANUAL CONVERSION INSTRUCTIONS")
        print("="*60)
        print("\nSince llama.cpp is not set up, follow these steps:")
        print("\n1. Clone llama.cpp:")
        print("   git clone https://github.com/ggerganov/llama.cpp.git")
        print("   cd llama.cpp")
        print("   pip install -r requirements.txt")
        print("   make")
        
        print("\n2. Convert your model to GGUF:")
        print(f"   python convert-hf-to-gguf.py {self.model_path} \\")
        print(f"     --outfile {self.output_dir}/phi-3-health-finetuned-fp16.gguf \\")
        print("     --outtype f16")
        
        print("\n3. Quantize to Q4_K_M (smaller size, faster inference):")
        print(f"   ./llama-quantize {self.output_dir}/phi-3-health-finetuned-fp16.gguf \\")
        print(f"     {self.gguf_output} Q4_K_M")
        
        print("\n4. Restart your FastAPI server")
        print("="*60 + "\n")
    
    def convert_using_ctransformers(self):
        """Alternative: Direct conversion using ctransformers (if available)"""
        print("\nAttempting conversion with ctransformers...")
        
        try:
            from ctransformers import AutoModelForCausalLM
            
            # Load and save as GGUF
            model = AutoModelForCausalLM.from_pretrained(
                str(self.model_path),
                model_type="phi3"
            )
            
            model.save(str(self.gguf_output))
            print(f"✓ Model converted: {self.gguf_output}")
            
        except ImportError:
            print("✗ ctransformers not available")
            return False
        except Exception as e:
            print(f"✗ Error: {e}")
            return False
        
        return True
    
    def run(self):
        """Execute conversion"""
        print("\n" + "="*60)
        print("GGUF Model Conversion")
        print("="*60 + "\n")
        
        try:
            has_llamacpp = self.check_requirements()
            
            if has_llamacpp:
                self.convert_using_llamacpp()
            else:
                # Try alternative method
                success = self.convert_using_ctransformers()
                
                if not success:
                    print("\n⚠ Automatic conversion not available.")
                    self.print_manual_instructions()
                    
                    # Ask if user wants to continue with manual conversion
                    print("\nOnce you've manually converted the model,")
                    print("place it at: models/phi-3-health-finetuned-q4.gguf")
        
        except Exception as e:
            print(f"\n✗ Conversion failed: {e}")
            self.print_manual_instructions()


def main():
    parser = argparse.ArgumentParser(description="Convert Phi-3 model to GGUF")
    parser.add_argument("--model_path", type=str, required=True,
                       help="Path to fine-tuned model directory")
    parser.add_argument("--output_dir", type=str, default="models",
                       help="Directory to save GGUF model")
    
    args = parser.parse_args()
    
    converter = GGUFConverter(args.model_path, args.output_dir)
    converter.run()


if __name__ == "__main__":
    main()
