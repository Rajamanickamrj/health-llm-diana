from typing import Dict, Any, Optional, List
from services.model_service import ModelService
import json


class DianaHealthAdvisor:
    """
    Diana - Enhanced Health Advisor with detailed, prescriptive recommendations
    Provides exact durations, portions, dosages, and measurements like a doctor's advice
    """
    
    def __init__(self, model_service: ModelService):
        self.model_service = model_service
        self.conversation_history = []
    
    async def chat(self, message: str, user_profile: Optional[Dict[str, Any]] = None, 
                   chat_history: Optional[List[Dict]] = None) -> str:
        """
        Interactive chat with Diana - maintains context and provides detailed advice
        """
        # Build context from profile
        profile_context = ""
        if user_profile and any(v for v in user_profile.values() if v):
            profile_context = self._format_profile_context(user_profile)
        
        # Build conversation context
        conversation_context = ""
        if chat_history:
            recent_history = chat_history[-6:]  # Last 3 exchanges
            conversation_context = "\n".join([
                f"{'User' if msg['role'] == 'user' else 'Diana'}: {msg['content']}"
                for msg in recent_history
            ])
        
        # Create detailed prompt
        prompt = self._create_detailed_chat_prompt(
            message, 
            profile_context, 
            conversation_context
        )
        
        response = self.model_service.generate(
            prompt,
            max_tokens=1024,
            temperature=0.7
        )
        
        return self._enhance_response_with_details(response)
    
    def _format_profile_context(self, profile: Dict[str, Any]) -> str:
        """Format user profile for context"""
        context_parts = []
        
        if profile.get('age'):
            context_parts.append(f"Age: {profile['age']} years")
        if profile.get('gender'):
            context_parts.append(f"Gender: {profile['gender']}")
        if profile.get('weight') and profile.get('height'):
            bmi = profile['weight'] / ((profile['height'] / 100) ** 2)
            context_parts.append(f"BMI: {bmi:.1f} (Weight: {profile['weight']}kg, Height: {profile['height']}cm)")
        if profile.get('activity_level'):
            context_parts.append(f"Activity: {profile['activity_level']}")
        if profile.get('sleep_hours'):
            context_parts.append(f"Sleep: {profile['sleep_hours']} hours/night")
        if profile.get('stress_level'):
            context_parts.append(f"Stress: {profile['stress_level']}")
        if profile.get('medical_conditions'):
            conditions = ', '.join(profile['medical_conditions'])
            if conditions:
                context_parts.append(f"Conditions: {conditions}")
        
        return '\n'.join(context_parts) if context_parts else ""
    
    def _create_detailed_chat_prompt(self, message: str, profile_context: str, 
                                    conversation_context: str) -> str:
        """Create prompt for Diana with emphasis on detailed, prescriptive advice"""
        
        system_instruction = """You are Diana, an expert AI health and longevity advisor. You provide DETAILED, SPECIFIC, and ACTIONABLE health recommendations similar to a doctor's prescription.

CRITICAL: Always include EXACT details in your recommendations:
- ⏱️ DURATION: How long to follow (weeks, months, "for 6 weeks then reassess")
- 🍽️ PORTIONS: Exact serving sizes (1 cup, 150g, 2 tablespoons)
- 💊 DOSAGES: Specific amounts for supplements (400mg, 1000 IU, 2 capsules daily)
- 📏 MEASUREMENTS: Precise quantities (30 minutes, 150 minutes per week, 8 hours)
- ⏰ TIMING: When to do things (morning, before meals, 30 minutes before bed)
- 🔄 FREQUENCY: How often (daily, 3x per week, every other day)

Format recommendations like a doctor's prescription:
1. **[Recommendation Title]**
   - What: [Exact action]
   - Amount: [Specific quantity/portion]
   - Duration: [How long to follow]
   - Timing: [When to do it]
   - Why: [Brief scientific reason]

Examples of GOOD responses:
✅ "Take 1000 IU Vitamin D3 daily with breakfast for 8 weeks, then reduce to 600 IU for maintenance"
✅ "Eat 1 cup (150g) of blueberries daily for 12 weeks to reduce inflammation"
✅ "Walk briskly for exactly 30 minutes, 5 days per week for 8 weeks, gradually increasing to 45 minutes"
✅ "Practice meditation for 15 minutes daily, preferably at 7am, for minimum 6 weeks to reduce cortisol"

Examples of BAD responses:
❌ "Exercise regularly" (too vague)
❌ "Eat more vegetables" (no portion size)
❌ "Take vitamin D" (no dosage or duration)
❌ "Get enough sleep" (no specific hours)

Your personality: Professional yet warm, encouraging, evidence-based, and precise."""

        prompt = f"""<|system|>
{system_instruction}<|end|>
"""
        
        if profile_context:
            prompt += f"""<|user|>
USER PROFILE:
{profile_context}<|end|>
"""
        
        if conversation_context:
            prompt += f"""<|context|>
RECENT CONVERSATION:
{conversation_context}<|end|>
"""
        
        prompt += f"""<|user|>
{message}<|end|>
<|assistant|>
"""
        
        return prompt
    
    def _enhance_response_with_details(self, response: str) -> str:
        """Post-process response to ensure it has detailed recommendations"""
        # Response is already detailed from the prompt, but we can add formatting
        return response.strip()
    
    async def get_detailed_plan(self, plan_type: str, user_profile: Dict[str, Any]) -> str:
        """
        Generate detailed plans (diet, exercise, sleep, etc.) with exact specifications
        """
        profile_context = self._format_profile_context(user_profile)
        
        plan_prompts = {
            'diet': self._create_diet_plan_prompt(profile_context),
            'exercise': self._create_exercise_plan_prompt(profile_context),
            'sleep': self._create_sleep_plan_prompt(profile_context),
            'supplement': self._create_supplement_plan_prompt(profile_context)
        }
        
        prompt = plan_prompts.get(plan_type, self._create_diet_plan_prompt(profile_context))
        
        response = self.model_service.generate(
            prompt,
            max_tokens=1200,
            temperature=0.7
        )
        
        return response
    
    def _create_diet_plan_prompt(self, profile_context: str) -> str:
        return f"""<|system|>
You are Diana, creating a detailed 7-day diet plan with EXACT portions, meal timing, and nutritional targets.<|end|>
<|user|>
USER PROFILE:
{profile_context}

Create a detailed 7-day meal plan with:
- Exact portion sizes (grams, cups, tablespoons)
- Meal timing (breakfast 7am, lunch 12pm, etc.)
- Calorie targets per meal
- Macro breakdown (protein, carbs, fats in grams)
- Shopping list with quantities
- Duration: Follow for 4 weeks, then reassess

Format each meal with exact measurements.<|end|>
<|assistant|>
"""
    
    def _create_exercise_plan_prompt(self, profile_context: str) -> str:
        return f"""<|system|>
You are Diana, creating a detailed 8-week exercise program with exact sets, reps, duration, and progression.<|end|>
<|user|>
USER PROFILE:
{profile_context}

Create a detailed exercise program including:
- Exact duration (30 mins, 45 mins, etc.)
- Specific exercises with sets × reps (3 sets × 12 reps)
- Rest periods (60 seconds between sets)
- Weekly schedule (Monday: Upper body, etc.)
- Progression plan (increase weight by 5% every 2 weeks)
- Duration: 8-week program with reassessment

Include warm-up and cool-down with exact timing.<|end|>
<|assistant|>
"""
    
    def _create_sleep_plan_prompt(self, profile_context: str) -> str:
        return f"""<|system|>
You are Diana, creating a detailed sleep optimization protocol with exact timing and durations.<|end|>
<|user|>
USER PROFILE:
{profile_context}

Create a detailed sleep protocol including:
- Exact sleep schedule (in bed by 10:30pm, wake 6:30am)
- Pre-sleep routine with timing (8pm: dim lights, 9pm: no screens, 10pm: meditation for 15 mins)
- Room conditions (temperature 65-68°F, humidity 40-50%)
- Supplements if needed (Magnesium 400mg at 9pm)
- Duration: Follow strictly for 4 weeks to reset circadian rhythm

Include troubleshooting for common issues.<|end|>
<|assistant|>
"""
    
    def _create_supplement_plan_prompt(self, profile_context: str) -> str:
        return f"""<|system|>
You are Diana, creating a detailed supplement protocol with exact dosages, timing, and duration.<|end|>
<|user|>
USER PROFILE:
{profile_context}

Create a detailed supplement recommendation including:
- Exact dosages (Vitamin D3: 1000 IU, Omega-3: 2000mg EPA/DHA)
- Timing (with meals, on empty stomach, before bed)
- Duration (8 weeks loading phase, then maintenance dose)
- Form (capsules, tablets, liquid)
- Quality markers (look for USP verified, third-party tested)
- Expected timeline for results

Only recommend evidence-based supplements.<|end|>
<|assistant|>
"""


# Keep old HealthAdvisor for backward compatibility
class HealthAdvisor:
    def __init__(self, model_service: ModelService):
        self.model_service = model_service

    async def get_advice(self, query: str, context: Optional[Dict[str, Any]] = None) -> str:
        prompt = self.model_service.create_health_prompt(query, context)
        response = self.model_service.generate(
            prompt,
            max_tokens=512,
            temperature=0.7
        )
        return response

    async def analyze_profile(self, profile: Dict[str, Any]) -> Dict[str, Any]:
        bmi = profile["weight"] / ((profile["height"] / 100) ** 2)

        profile_summary = f"""
Age: {profile['age']} years
Gender: {profile['gender']}
BMI: {bmi:.1f}
Activity Level: {profile['activity_level']}
Diet: {profile.get('diet_type', 'not specified')}
Sleep: {profile.get('sleep_hours', 'not specified')} hours
Stress Level: {profile.get('stress_level', 'not specified')}
Medical Conditions: {', '.join(profile.get('medical_conditions', [])) or 'none reported'}
"""

        query = f"""Based on this health profile, provide a comprehensive analysis and 5 specific, actionable recommendations to improve longevity and healthspan:

{profile_summary}

Format your response as:
1. Overall Assessment: [brief assessment]
2. Risk Factors: [key concerns]
3. Recommendations:
   - [recommendation 1]
   - [recommendation 2]
   - [recommendation 3]
   - [recommendation 4]
   - [recommendation 5]
"""

        prompt = self.model_service.create_health_prompt(query)
        response = self.model_service.generate(
            prompt,
            max_tokens=768,
            temperature=0.6
        )

        recommendations = self._extract_recommendations(response)

        return {
            "profile_summary": profile_summary,
            "bmi": round(bmi, 1),
            "bmi_category": self._get_bmi_category(bmi),
            "full_analysis": response,
            "recommendations": recommendations
        }

    async def predict_longevity(self, profile: Dict[str, Any]) -> Dict[str, Any]:
        bmi = profile["weight"] / ((profile["height"] / 100) ** 2)

        query = f"""Based on scientific research on longevity factors, estimate the health impact of this profile:

Age: {profile['age']}
Gender: {profile['gender']}
BMI: {bmi:.1f}
Activity Level: {profile['activity_level']}
Sleep: {profile.get('sleep_hours', 7)} hours
Stress: {profile.get('stress_level', 'moderate')}

Provide:
1. Key positive factors contributing to longevity
2. Key risk factors that may reduce lifespan
3. Overall longevity outlook (excellent/good/fair/needs improvement)
4. Most impactful change this person could make
"""

        prompt = self.model_service.create_health_prompt(query)
        response = self.model_service.generate(
            prompt,
            max_tokens=512,
            temperature=0.6
        )

        longevity_score = self._calculate_longevity_score(profile, bmi)

        return {
            "longevity_score": longevity_score,
            "score_interpretation": self._interpret_score(longevity_score),
            "detailed_analysis": response,
            "factors": self._analyze_factors(profile, bmi)
        }

    def _get_bmi_category(self, bmi: float) -> str:
        if bmi < 18.5:
            return "Underweight"
        elif bmi < 25:
            return "Normal weight"
        elif bmi < 30:
            return "Overweight"
        else:
            return "Obese"

    def _extract_recommendations(self, response: str) -> List[str]:
        recommendations = []
        lines = response.split('\n')
        for line in lines:
            line = line.strip()
            if line.startswith('-') or line.startswith('•'):
                recommendations.append(line[1:].strip())
            elif len(recommendations) < 5 and len(line) > 20 and not line.endswith(':'):
                if any(word in line.lower() for word in ['recommend', 'should', 'try', 'consider', 'focus']):
                    recommendations.append(line)

        return recommendations[:5] if recommendations else ["Consult with healthcare provider for personalized advice"]

    def _calculate_longevity_score(self, profile: Dict[str, Any], bmi: float) -> int:
        score = 50

        if 18.5 <= bmi <= 25:
            score += 15
        elif 25 < bmi <= 27:
            score += 8
        elif bmi < 18.5 or bmi > 30:
            score -= 10

        activity_scores = {
            "sedentary": -10,
            "lightly active": 0,
            "moderately active": 10,
            "very active": 15,
            "extremely active": 12
        }
        score += activity_scores.get(profile.get("activity_level", "").lower(), 0)

        sleep_hours = profile.get("sleep_hours", 7)
        if 7 <= sleep_hours <= 9:
            score += 10
        elif 6 <= sleep_hours < 7 or 9 < sleep_hours <= 10:
            score += 5
        else:
            score -= 5

        stress_scores = {
            "low": 10,
            "moderate": 0,
            "high": -10,
            "very high": -15
        }
        score += stress_scores.get(profile.get("stress_level", "").lower(), 0)

        conditions_count = len(profile.get("medical_conditions", []))
        score -= conditions_count * 5

        return max(0, min(100, score))

    def _interpret_score(self, score: int) -> str:
        if score >= 80:
            return "Excellent - Your lifestyle choices strongly support longevity"
        elif score >= 65:
            return "Good - You're on the right track with room for optimization"
        elif score >= 50:
            return "Fair - Several areas could be improved for better health outcomes"
        else:
            return "Needs Improvement - Consider making significant lifestyle changes"

    def _analyze_factors(self, profile: Dict[str, Any], bmi: float) -> Dict[str, str]:
        factors = {}

        if 18.5 <= bmi <= 25:
            factors["bmi"] = "positive"
        else:
            factors["bmi"] = "negative"

        activity = profile.get("activity_level", "").lower()
        if "active" in activity and activity != "lightly active":
            factors["activity"] = "positive"
        else:
            factors["activity"] = "negative"

        sleep_hours = profile.get("sleep_hours", 7)
        factors["sleep"] = "positive" if 7 <= sleep_hours <= 9 else "negative"

        stress = profile.get("stress_level", "").lower()
        factors["stress"] = "positive" if stress in ["low", "minimal"] else "negative"

        return factors
