# 🚀 Quick Start Guide - Health LLM Diana

## 1. Setup (One Time - 10 minutes)

### Option A: Automated Setup (Recommended)
```powershell
# Run setup script
powershell -ExecutionPolicy Bypass -File setup.ps1
```

### Option B: Manual Setup
```powershell
# Create virtual environment
python -m venv venv

# Activate it
.\venv\Scripts\Activate.ps1

# Install dependencies
pip install -r requirements.txt

# Generate sample dataset
python fine_tune/prepare_data.py
```

## 2. Start the Server

```powershell
# Make sure virtual environment is activated
.\venv\Scripts\Activate.ps1

# Run the application
python main.py
```

**First run**: Model will download automatically (~2.3GB, 5-10 minutes)
**Subsequent runs**: Model loads from disk (30 seconds)

## 3. Test the API

Open your browser:
- **Interactive API Docs**: http://localhost:8000/docs
- **Health Check**: http://localhost:8000/health

### Try Your First Request

**PowerShell**:
```powershell
$body = @{
    query = "What are the key factors for longevity?"
} | ConvertTo-Json

Invoke-RestMethod -Uri "http://localhost:8000/api/ask" -Method Post -Body $body -ContentType "application/json"
```

**Python**:
```python
import requests

response = requests.post(
    "http://localhost:8000/api/ask",
    json={"query": "What are the key factors for longevity?"}
)

print(response.json()["response"])
```

## 4. Fine-Tune (Optional - Advanced)

### Step 1: Prepare Dataset
```powershell
# Edit fine_tune/prepare_data.py to add your health data
# Then generate formatted dataset:
python fine_tune/prepare_data.py
```

### Step 2: Fine-Tune
```powershell
# This takes 1-3 hours on CPU
python fine_tune/fine_tune_phi3.py
```

### Step 3: Convert to GGUF
```powershell
# Replace TIMESTAMP with actual output folder
python fine_tune/convert_to_gguf.py --model_path fine_tune/outputs/phi3-health-finetuned-TIMESTAMP
```

### Step 4: Restart Server
```powershell
# Server will automatically use fine-tuned model
python main.py
```

## 🎯 Common Use Cases

### Health Profile Analysis
```powershell
$profile = @{
    age = 45
    gender = "male"
    weight = 80
    height = 175
    activity_level = "moderate"
    sleep_hours = 7
    stress_level = "moderate"
} | ConvertTo-Json

Invoke-RestMethod -Uri "http://localhost:8000/api/analyze-profile" -Method Post -Body $profile -ContentType "application/json"
```

### Longevity Prediction
```powershell
$profile = @{
    age = 50
    gender = "female"
    weight = 65
    height = 165
    activity_level = "very active"
    sleep_hours = 8
    stress_level = "low"
} | ConvertTo-Json

Invoke-RestMethod -Uri "http://localhost:8000/api/longevity-prediction" -Method Post -Body $profile -ContentType "application/json"
```

## 🔧 Troubleshooting

### "Module not found" error
```powershell
# Ensure virtual environment is activated
.\venv\Scripts\Activate.ps1

# Reinstall dependencies
pip install -r requirements.txt
```

### Server won't start
```powershell
# Check if port 8000 is in use
netstat -ano | findstr :8000

# Kill process if needed (replace PID)
taskkill /PID <PID> /F

# Or use different port
$env:PORT=8080; python main.py
```

### Model download fails
```powershell
# Manually download model
Invoke-WebRequest -Uri "https://huggingface.co/microsoft/Phi-3-mini-4k-instruct-gguf/resolve/main/Phi-3-mini-4k-instruct-q4.gguf" -OutFile "models/phi-3-mini-4k-instruct-q4.gguf"
```

### Out of memory
- Close other applications
- Use smaller context window in config.py
- Consider upgrading RAM

## 📚 Next Steps

1. ✅ Read full documentation: `README.md`
2. ✅ Explore API: http://localhost:8000/docs
3. ✅ Check configuration: `config.py`
4. ✅ Add custom health data: `fine_tune/prepare_data.py`
5. ✅ Fine-tune for your use case

## 🎓 Learning Resources

- **Phi-3 Model**: https://huggingface.co/microsoft/Phi-3-mini-4k-instruct
- **FastAPI Docs**: https://fastapi.tiangolo.com/
- **llama.cpp**: https://github.com/ggerganov/llama.cpp
- **Health Datasets**: See README.md for recommendations

## ⚠️ Important Notes

- First run downloads ~2.3GB model
- Requires ~4.5GB RAM when running
- Not a substitute for medical advice
- All processing is 100% local (privacy-friendly)

## 💬 Support

For questions or issues:
1. Check README.md troubleshooting section
2. Review this quick start guide
3. Check API documentation at /docs

---

**Ready to improve health outcomes with AI! 🎯**
