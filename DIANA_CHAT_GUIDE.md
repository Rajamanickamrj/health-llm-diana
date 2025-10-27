# Diana - Interactive Chat UI Guide

## 🎯 What's New

Diana is now an **interactive chat advisor** with a beautiful web interface! She provides detailed, prescriptive health recommendations with **exact measurements, durations, and dosages** like a doctor's prescription.

## ✨ New Features

### 1. **Interactive Chat Interface**
- 💬 Real-time conversation with Diana
- 👤 Personalized based on your health profile
- 🧠 Context-aware (remembers conversation history)
- 📱 Responsive design (works on mobile, tablet, desktop)
- 🎨 Beautiful, modern UI with smooth animations

### 2. **Detailed, Prescriptive Recommendations**
Diana now provides **exact specifications** for every recommendation:

#### ⏱️ **Duration**
- "Follow for 8 weeks, then reassess"
- "Continue for 12 weeks for optimal results"
- "Minimum 6 weeks to see benefits"

#### 🍽️ **Food Portions**
- "1 cup (150g) of blueberries daily"
- "3 ounces (85g) salmon twice per week"
- "2 tablespoons (30ml) olive oil per day"

#### 💊 **Supplement Dosages**
- "Vitamin D3: 1000 IU daily with breakfast for 8 weeks"
- "Magnesium: 400mg taken 1 hour before bed"
- "Omega-3: 2000mg EPA/DHA from fish oil, twice daily with meals"

#### 📏 **Exercise Measurements**
- "Walk briskly for exactly 30 minutes, 5 days per week"
- "Strength training: 3 sets × 12 reps with 60-second rest"
- "Increase weight by 5% every 2 weeks"

#### ⏰ **Timing**
- "Take in morning with breakfast (7-8am)"
- "Practice meditation at 7:00am for 15 minutes"
- "No screens after 9:00pm"

### 3. **Health Profile Integration**
- Save your health information once
- Diana personalizes all advice based on:
  - Age, gender, weight, height
  - Activity level and sleep patterns
  - Stress level and medical conditions
  - Current lifestyle factors

### 4. **Conversation Context**
- Diana remembers your previous questions
- Builds on earlier recommendations
- Provides follow-up advice naturally
- Tracks your health journey

## 🚀 How to Use

### Step 1: Start the Server

```powershell
# Make sure you're in the project directory
cd c:\MyFiles\IDEWorksSpace\PyCharm\health-llm-diana

# Activate virtual environment
.\venv\Scripts\Activate.ps1

# Start the server
python main.py
```

### Step 2: Open Diana Chat

Open your browser and go to:
```
http://localhost:8000
```

You'll see Diana's chat interface!

### Step 3: Set Up Your Profile (Optional but Recommended)

1. Click the **profile icon** (👤) in the header
2. Fill in your health information:
   - Age, gender, weight, height
   - Activity level (sedentary to very active)
   - Sleep hours per night
   - Stress level
   - Any medical conditions
3. Click **Save Profile**

Your profile is saved locally and used to personalize all recommendations!

### Step 4: Start Chatting!

#### Quick Start Options
Click any quick action button:
- 🌟 **Longevity Factors** - Learn key factors for living longer
- 📊 **Health Analysis** - Get analysis based on your profile
- 🥗 **Diet Plan** - Request a detailed meal plan
- 💪 **Exercise Plan** - Get a workout routine

#### Or Ask Anything
Type your own questions like:
- "Create a detailed 7-day meal plan for me"
- "What supplements should I take and what dosage?"
- "Give me an exact exercise routine with sets and reps"
- "How can I improve my sleep? Give me exact timing"
- "I want to lose weight. Give me a specific plan"

## 📋 Example Conversations

### Example 1: Diet Plan Request

**You:** "Give me a detailed diet plan with exact portions and timing"

**Diana:** "Based on your profile (45 years, moderately active), here's your 7-day meal plan:

**Week 1-4 Meal Plan** (Follow for 4 weeks, then reassess)

**Monday:**
- **7:00am Breakfast** (400 calories)
  - 1 cup (80g) oatmeal cooked in water
  - 1 medium banana (118g)
  - 2 tablespoons (20g) almonds
  - 1 cup (240ml) green tea

- **12:30pm Lunch** (500 calories)
  - Grilled chicken breast: 4 ounces (113g)
  - Mixed salad: 2 cups (150g)
  - Olive oil dressing: 1 tablespoon (15ml)
  - Quinoa: 3/4 cup (140g) cooked

[... continues with exact measurements for each meal ...]

**Duration:** Follow strictly for 4 weeks. Track weight weekly. Reassess after 28 days."

### Example 2: Exercise Routine

**You:** "I need an exercise plan with exact sets and reps"

**Diana:** "**8-Week Progressive Strength & Cardio Program**

**Week 1-2: Foundation Phase**

**Monday - Upper Body:**
- Warm-up: 5 minutes brisk walking
- Push-ups: 3 sets × 12 reps (60 sec rest)
- Dumbbell rows: 3 sets × 12 reps per arm (10 lbs)
- Shoulder press: 3 sets × 10 reps (8 lbs dumbbells)
- Bicep curls: 3 sets × 15 reps (8 lbs)
- Cool-down: 5 minutes stretching

**Tuesday - Cardio:**
- Brisk walking: 30 minutes at 3.5 mph
- Target heart rate: 60-70% max (120-140 bpm for you)

[... continues with detailed daily schedule ...]

**Progression:**
- Week 3-4: Increase weight by 5%
- Week 5-6: Increase reps to 15 per set
- Week 7-8: Increase weight by another 5%

**Duration:** Complete full 8-week cycle. Reassess strength gains."

### Example 3: Supplement Protocol

**You:** "What supplements should I take? Give me exact dosages and timing"

**Diana:** "**Personalized Supplement Protocol**

Based on your profile (age 45, moderate activity, sleep 6-7 hours):

**1. Vitamin D3**
- **Dosage:** 2000 IU daily
- **Timing:** 8:00am with breakfast (fat-containing meal)
- **Duration:** 8 weeks loading phase, then reduce to 1000 IU maintenance
- **Form:** Softgel capsules (better absorption)
- **Why:** Your age and potentially limited sun exposure
- **Expected results:** Energy improvement in 4-6 weeks

**2. Omega-3 (EPA/DHA)**
- **Dosage:** 2000mg combined EPA+DHA
- **Timing:** 1000mg with breakfast, 1000mg with dinner
- **Duration:** Ongoing (maintenance supplement)
- **Form:** Molecularly distilled fish oil (check for IFOS certification)
- **Why:** Heart health, inflammation reduction
- **Expected results:** Mood/focus improvement in 6-8 weeks

**3. Magnesium Glycinate**
- **Dosage:** 400mg elemental magnesium
- **Timing:** 9:00pm (1 hour before bed)
- **Duration:** Ongoing for sleep quality
- **Form:** Glycinate form (best absorbed, no laxative effect)
- **Why:** Supports sleep, muscle recovery
- **Expected results:** Better sleep within 2 weeks

[... continues with more details ...]

**Total monthly cost:** Approximately $35-50
**Reassessment:** After 12 weeks, check vitamin D levels with doctor"

## 🎨 UI Features

### Chat Interface
- **Smooth animations** - Messages slide in naturally
- **Typing indicator** - See when Diana is thinking
- **Time stamps** - Track when advice was given
- **Formatted messages** - Recommendations displayed in cards
- **Scrollable history** - Review past conversations

### Profile Panel
- **Slide-in panel** - Doesn't interrupt conversation
- **Auto-save** - Profile saved to browser
- **Quick access** - Always available in header
- **Form validation** - Ensures data quality

### Quick Actions
- **Pre-built queries** - Get started fast
- **Common topics** - Longevity, diet, exercise, analysis
- **One-click** - Send message instantly

## 💡 Tips for Best Results

### 1. **Fill Out Your Profile**
Diana gives much more personalized advice when she knows:
- Your age and physical stats
- Activity and sleep patterns
- Current health status

### 2. **Be Specific in Questions**
Instead of: *"How do I exercise?"*
Try: *"Give me a 12-week strength training program with exact sets, reps, and progression plan"*

### 3. **Ask for Exact Details**
Diana is trained to provide:
- Exact measurements and portions
- Specific durations
- Precise timing
- Detailed instructions

Keywords that work well:
- "exact", "specific", "detailed"
- "how much", "how long", "when"
- "give me measurements", "include timing"

### 4. **Follow Up**
Diana remembers your conversation:
- "Can you adjust that for my schedule?"
- "What if I can't do that exercise?"
- "Give me alternatives for the salmon"

### 5. **Request Plans**
Ask for complete programs:
- "Create a 30-day meal plan"
- "Design an 8-week workout routine"
- "Give me a sleep optimization protocol"

## 🔄 Old API Still Works

The original REST API endpoints are still available:
- `/api/ask` - General health questions
- `/api/analyze-profile` - Profile analysis
- `/api/longevity-prediction` - Longevity score
- `/api/detailed-plan` - Structured plans
- `/docs` - Full API documentation

## 📱 Mobile Friendly

Diana works great on:
- 📱 Smartphones
- 📱 Tablets  
- 💻 Desktops
- 🖥️ Large displays

The interface adapts to your screen size!

## ⚙️ Advanced Features

### Clear Chat
Click the trash icon (🗑️) to start fresh while keeping your profile.

### Export Conversation
*Coming soon:* Save chat history as PDF

### Share Recommendations
*Coming soon:* Share specific advice with your doctor

## 🔐 Privacy

- ✅ **100% Local** - All processing on your computer
- ✅ **No Cloud** - Messages never leave your system
- ✅ **Browser Storage** - Profile saved only in your browser
- ✅ **No Tracking** - Zero analytics or data collection

## ⚠️ Important Disclaimers

### Medical Advice
Diana provides **general health information and evidence-based recommendations**, NOT medical advice. Always:
- Consult your doctor before starting new supplements
- Discuss major diet/exercise changes with healthcare provider
- Get professional help for medical conditions
- Don't stop prescribed medications without doctor approval

### Supplement Safety
- Check with doctor about drug interactions
- Verify you need supplements (blood tests recommended)
- Buy from reputable brands (USP, NSF, or IFOS certified)
- Start one supplement at a time

### Exercise Caution
- Start slowly if new to exercise
- Stop if you experience pain (not normal muscle soreness)
- Get medical clearance if over 50 or have health conditions
- Use proper form to avoid injury

## 🆘 Troubleshooting

### Diana Not Responding
- Check server is running: `http://localhost:8000/health`
- Look at terminal for errors
- Refresh the page
- Clear browser cache

### Profile Not Saving
- Enable localStorage in browser
- Check browser isn't in incognito mode
- Try a different browser

### Slow Responses
- First response takes longer (model warm-up)
- Subsequent responses faster
- Check CPU usage (may need to close other apps)
- Consider GPU acceleration if available

### Connection Errors
- Verify server is running on port 8000
- Check firewall isn't blocking
- Try: `http://127.0.0.1:8000` instead

## 🎯 What's Next?

Future improvements planned:
- 🔊 Voice input/output
- 📊 Progress tracking charts
- 🥗 Integration with food databases
- 📅 Calendar sync for reminders
- 📱 Mobile app
- 🌐 Multi-language support

---

## 🚀 Ready to Start?

```powershell
# Start Diana now!
python main.py

# Then open: http://localhost:8000
```

**Welcome to your personal health advisor with EXACT, DETAILED, PRESCRIPTIVE recommendations! 💜**

---

*Diana - Because your health deserves precise, personalized attention.*
