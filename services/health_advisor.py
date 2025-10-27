from typing import Dict, Any, Optional, List
from services.model_service import ModelService
import json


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
