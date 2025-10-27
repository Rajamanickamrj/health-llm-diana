# Diana Health Advisor - Complete System Architecture

## 🏗️ System Overview

```
┌─────────────────────────────────────────────────────────────────┐
│                         USER                                      │
│                     (Your Browser)                                │
└───────────────┬─────────────────────────────────────────────────┘
                │
                │ HTTP Request
                │
┌───────────────▼─────────────────────────────────────────────────┐
│                   DIANA CHAT UI                                   │
│  ┌─────────────────────────────────────────────────────────────┐│
│  │ templates/chat.html                                          ││
│  │ - Avatar & header                                            ││
│  │ - Chat messages                                              ││
│  │ - Profile panel                                              ││
│  │ - Quick actions                                              ││
│  │ - Input form                                                 ││
│  └─────────────────────────────────────────────────────────────┘│
│  ┌─────────────────────────────────────────────────────────────┐│
│  │ static/css/chat.css                                          ││
│  │ - Modern styling                                             ││
│  │ - Animations                                                 ││
│  │ - Responsive design                                          ││
│  └─────────────────────────────────────────────────────────────┘│
│  ┌─────────────────────────────────────────────────────────────┐│
│  │ static/js/chat.js                                            ││
│  │ - Profile management                                         ││
│  │ - Chat functionality                                         ││
│  │ - API communication                                          ││
│  │ - Message formatting                                         ││
│  └─────────────────────────────────────────────────────────────┘│
└───────────────┬─────────────────────────────────────────────────┘
                │
                │ POST /api/chat
                │ { message, profile, history }
                │
┌───────────────▼─────────────────────────────────────────────────┐
│                   FASTAPI SERVER                                  │
│                    (main.py)                                      │
│                                                                   │
│  Routes:                                                          │
│  ┌─────────────────────────────────────────────────────────────┐│
│  │ GET  /                  → Chat UI                            ││
│  │ POST /api/chat          → Interactive chat                   ││
│  │ POST /api/detailed-plan → Get structured plans               ││
│  │ POST /api/ask           → General questions (legacy)         ││
│  │ POST /api/analyze       → Profile analysis (legacy)          ││
│  │ GET  /docs              → API documentation                  ││
│  └─────────────────────────────────────────────────────────────┘│
└───────────────┬─────────────────────────────────────────────────┘
                │
                │ Call Diana Advisor
                │
┌───────────────▼─────────────────────────────────────────────────┐
│              DIANA HEALTH ADVISOR                                 │
│           (services/diana_advisor.py)                             │
│                                                                   │
│  Functions:                                                       │
│  ┌─────────────────────────────────────────────────────────────┐│
│  │ chat()                                                       ││
│  │ - Formats user profile                                       ││
│  │ - Builds conversation context                               ││
│  │ - Creates detailed prompt                                    ││
│  │ - Emphasizes exact measurements                              ││
│  │                                                               ││
│  │ get_detailed_plan()                                          ││
│  │ - Diet plans with portions                                   ││
│  │ - Exercise with sets/reps                                    ││
│  │ - Sleep protocols with timing                                ││
│  │ - Supplement dosages                                         ││
│  └─────────────────────────────────────────────────────────────┘│
│                                                                   │
│  Prompt Engineering:                                              │
│  ┌─────────────────────────────────────────────────────────────┐│
│  │ CRITICAL: Include EXACT details:                             ││
│  │ ⏱️  DURATION: How long (weeks/months)                        ││
│  │ 🍽️  PORTIONS: Exact sizes (g, cups)                          ││
│  │ 💊 DOSAGES: Specific amounts (mg, IU)                        ││
│  │ 📏 MEASUREMENTS: Precise quantities                           ││
│  │ ⏰ TIMING: When to do (7am, before meals)                    ││
│  │ 🔄 FREQUENCY: How often (daily, 3x/week)                     ││
│  └─────────────────────────────────────────────────────────────┘│
└───────────────┬─────────────────────────────────────────────────┘
                │
                │ Generate response
                │
┌───────────────▼─────────────────────────────────────────────────┐
│               MODEL SERVICE                                       │
│           (services/model_service.py)                             │
│                                                                   │
│  Responsibilities:                                                │
│  ┌─────────────────────────────────────────────────────────────┐│
│  │ - Load Phi-3 GGUF model                                      ││
│  │ - Cache management                                           ││
│  │ - Model reuse detection                                      ││
│  │ - Download if needed                                         ││
│  │ - LLM inference                                              ││
│  │ - Token generation                                           ││
│  └─────────────────────────────────────────────────────────────┘│
└───────────────┬─────────────────────────────────────────────────┘
                │
                │ Inference request
                │
┌───────────────▼─────────────────────────────────────────────────┐
│                 PHI-3 GGUF MODEL                                  │
│            (llama-cpp-python)                                     │
│                                                                   │
│  Model: microsoft/Phi-3-mini-4k-instruct                          │
│  Format: GGUF Q4_K_M (4-bit quantized)                            │
│  Size: 2.3GB                                                      │
│  Context: 4096 tokens                                             │
│                                                                   │
│  Location:                                                        │
│  ┌─────────────────────────────────────────────────────────────┐│
│  │ models/phi-3-mini-4k-instruct-q4.gguf       (base)          ││
│  │ models/phi-3-health-finetuned-q4.gguf       (fine-tuned)    ││
│  └─────────────────────────────────────────────────────────────┘│
│                                                                   │
│  Inference:                                                       │
│  ┌─────────────────────────────────────────────────────────────┐│
│  │ CPU-optimized (multi-threaded)                               ││
│  │ ~40-50 tokens/second                                         ││
│  │ 100% local processing                                        ││
│  │ No internet required                                         ││
│  └─────────────────────────────────────────────────────────────┘│
└───────────────┬─────────────────────────────────────────────────┘
                │
                │ Generated text
                │
┌───────────────▼─────────────────────────────────────────────────┐
│                  RESPONSE FLOW                                    │
│                                                                   │
│  1. Model generates text with exact details                      │
│  2. DianaAdvisor enhances formatting                              │
│  3. FastAPI returns JSON response                                 │
│  4. JavaScript formats as HTML                                    │
│  5. User sees beautiful recommendation cards                      │
└───────────────────────────────────────────────────────────────────┘


┌─────────────────────────────────────────────────────────────────┐
│                  DATA FLOW EXAMPLE                                │
└─────────────────────────────────────────────────────────────────┘

User Input:
"Give me a detailed diet plan"

↓

Profile Context:
{
  "age": 45,
  "weight": 80,
  "height": 175,
  "activity_level": "moderate"
}

↓

Conversation History:
[Previous 6 messages for context]

↓

Diana creates prompt:
"You are Diana... CRITICAL: Include EXACT details...
 User Profile: Age 45, Weight 80kg...
 Question: Give me a detailed diet plan"

↓

Phi-3 Model generates:
"Based on your profile, here's your meal plan:
 Monday Breakfast (7:00am):
 - Oatmeal: 1 cup (80g) cooked
 - Banana: 1 medium (118g)
 - Almonds: 2 tbsp (20g)
 Duration: Follow for 4 weeks..."

↓

Response formatted:
{
  "success": true,
  "response": "...",
  "model": "phi-3-health-finetuned",
  "advisor": "Diana"
}

↓

JavaScript renders:
[Beautiful chat bubble with recommendation cards]

↓

User sees detailed advice with exact measurements!


┌─────────────────────────────────────────────────────────────────┐
│                  FILE STRUCTURE                                   │
└─────────────────────────────────────────────────────────────────┘

health-llm-diana/
├── 🖥️ Frontend
│   ├── templates/
│   │   └── chat.html              ← Diana UI
│   └── static/
│       ├── css/
│       │   └── chat.css            ← Styling
│       └── js/
│           └── chat.js             ← Interactivity
│
├── 🔧 Backend
│   ├── main.py                     ← FastAPI app
│   └── services/
│       ├── model_service.py        ← LLM management
│       ├── health_advisor.py       ← Legacy advisor
│       └── diana_advisor.py        ← New Diana!
│
├── 🤖 AI/ML
│   ├── models/                     ← GGUF models
│   └── fine_tune/
│       ├── prepare_data.py         ← Dataset prep
│       ├── fine_tune_phi3.py       ← LoRA training
│       └── convert_to_gguf.py      ← Model conversion
│
├── 📚 Documentation
│   ├── README.md                   ← Main guide
│   ├── START_HERE.md               ← Quick start
│   ├── DIANA_CHAT_GUIDE.md         ← Chat guide
│   ├── CHAT_UI_SUMMARY.md          ← Implementation
│   └── QUICKSTART.md               ← API quickstart
│
├── 🚀 Utilities
│   ├── start_diana.ps1             ← Launcher
│   ├── setup.ps1                   ← Setup script
│   ├── test_api.py                 ← API tests
│   └── requirements.txt            ← Dependencies
│
└── ⚙️ Configuration
    ├── config.py                   ← App config
    ├── .env.example                ← Env template
    └── .gitignore                  ← Git rules


┌─────────────────────────────────────────────────────────────────┐
│                  TECHNOLOGY STACK                                 │
└─────────────────────────────────────────────────────────────────┘

Frontend:
  🌐 HTML5 - Structure
  🎨 CSS3 - Styling (custom, no frameworks)
  ⚡ Vanilla JavaScript - Interactivity
  📦 No build tools required

Backend:
  🐍 Python 3.9+
  ⚡ FastAPI - Web framework
  🎨 Jinja2 - Template engine
  🔄 Async/await - Non-blocking I/O

AI/ML:
  🤖 Phi-3-mini-4k-instruct - Language model
  📦 GGUF format - Efficient inference
  🔢 4-bit quantization - Memory efficient
  🦙 llama-cpp-python - Inference engine

Storage:
  💾 localStorage - Profile data (browser)
  📁 File system - Model files
  🔍 No database - Simple & portable


┌─────────────────────────────────────────────────────────────────┐
│                  KEY FEATURES                                     │
└─────────────────────────────────────────────────────────────────┘

✅ Interactive Chat UI
   - Real-time conversation
   - Typing indicators
   - Message history
   - Profile integration

✅ Detailed Recommendations
   - Exact durations (weeks/months)
   - Precise portions (g, cups, oz)
   - Specific dosages (mg, IU, mcg)
   - Exact timing (7am, before meals)
   - Frequency specs (daily, 3x/week)

✅ Profile Management
   - Save health data
   - Auto-populate forms
   - Personalized advice
   - Privacy-first (local storage)

✅ Beautiful Design
   - Modern, clean interface
   - Smooth animations
   - Responsive layout
   - Professional aesthetics

✅ 100% Local & Private
   - No cloud processing
   - No data transmission
   - Offline capable
   - HIPAA-friendly


┌─────────────────────────────────────────────────────────────────┐
│                  QUICK START                                      │
└─────────────────────────────────────────────────────────────────┘

1️⃣ Setup (one time):
   powershell -ExecutionPolicy Bypass -File setup.ps1

2️⃣ Launch Diana:
   powershell -ExecutionPolicy Bypass -File start_diana.ps1

3️⃣ Open Browser:
   http://localhost:8000

4️⃣ Set Profile:
   Click 👤 icon, enter health data, save

5️⃣ Start Chatting:
   Ask anything about health, diet, exercise!


┌─────────────────────────────────────────────────────────────────┐
│                  SUCCESS!                                         │
│                                                                   │
│  Diana is ready to provide detailed, prescriptive health advice  │
│  with exact measurements, durations, and timing - all running    │
│  100% locally on your system!                                    │
│                                                                   │
│  💜 Welcome to precision health guidance!                        │
└─────────────────────────────────────────────────────────────────┘
