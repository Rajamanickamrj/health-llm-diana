import json
from pathlib import Path
from typing import List, Dict


class HealthDatasetPreparator:
    """
    Prepare health-related datasets for fine-tuning Phi-3 model.

    This script helps convert health datasets into the format needed for fine-tuning.
    Common health datasets you can use:
    - NHANES (National Health and Nutrition Examination Survey)
    - MIMIC-III/IV (Medical Information Mart for Intensive Care)
    - UK Biobank (requires application)
    - BRFSS (Behavioral Risk Factor Surveillance System)
    """

    def __init__(self, output_dir: str = "fine_tune/data"):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)

    def create_training_example(
        self,
        instruction: str,
        input_text: str,
        output_text: str
    ) -> Dict:
        return {
            "instruction": instruction,
            "input": input_text,
            "output": output_text
        }

    def format_for_phi3(self, examples: List[Dict]) -> List[str]:
        formatted = []
        for ex in examples:
            prompt = f"""<|system|>
You are a knowledgeable health and longevity advisor providing evidence-based recommendations.<|end|>
<|user|>
{ex['instruction']}

{ex['input']}<|end|>
<|assistant|>
{ex['output']}<|end|>"""
            formatted.append(prompt)
        return formatted

    def create_sample_dataset(self):
        """
        Create comprehensive health and longevity training dataset.
        Based on evidence from scientific research and health organizations.
        """
        examples = [
            {
                "instruction": "Provide longevity advice based on this health profile.",
                "input": "Age: 45, BMI: 26.5, Activity: sedentary, Sleep: 5-6 hours, Stress: high",
                "output": "Based on your profile, here are key recommendations to improve longevity:\n\n1. **Increase Physical Activity**: Aim for 150 minutes of moderate aerobic activity weekly. Start with 20-minute walks daily. Studies show even modest activity reduces mortality risk by 14%.\n\n2. **Improve Sleep Quality**: Target 7-8 hours per night. Establish a consistent sleep schedule and limit screen time before bed. Chronic sleep deprivation increases mortality risk by 12%.\n\n3. **Stress Management**: Practice daily stress reduction techniques like meditation, deep breathing, or yoga for 10-15 minutes. Chronic stress accelerates cellular aging.\n\n4. **Weight Management**: With a BMI of 26.5, losing 5-10 pounds through diet and exercise could reduce health risks. Aim for BMI 18.5-25 range.\n\n5. **Nutrition Focus**: Adopt a Mediterranean-style diet rich in vegetables, fruits, whole grains, and omega-3 fatty acids. This diet pattern reduces all-cause mortality by 20-25%."
            },
            {
                "instruction": "Explain the impact of diet on longevity.",
                "input": "What dietary changes have the most significant impact on lifespan?",
                "output": "Research shows several dietary factors significantly impact longevity:\n\n1. **Caloric Restriction**: Moderate calorie reduction (10-30% without malnutrition) has shown life-extending effects in multiple studies. Focus on nutrient-dense, low-calorie foods.\n\n2. **Mediterranean Diet**: Associated with 20-25% reduced mortality risk, emphasizing olive oil, fish, vegetables, legumes, and whole grains. The Lyon Diet Heart Study showed 70% reduction in cardiovascular events.\n\n3. **Plant-Based Foods**: Higher intake of fruits, vegetables, legumes, and nuts correlates with increased lifespan. Aim for 5-9 servings of fruits/vegetables daily.\n\n4. **Reduce Processed Foods**: Limiting ultra-processed foods, added sugars, and excessive red meat reduces chronic disease risk. Each 10% increase in ultra-processed food intake linked to 14% higher mortality.\n\n5. **Intermittent Fasting**: Time-restricted eating (12-16 hour fasting window) may promote cellular repair (autophagy) and metabolic health.\n\n6. **Omega-3 Fatty Acids**: From fish, walnuts, and flaxseed support cardiovascular and brain health. Aim for 2-3 servings of fatty fish weekly."
            },
            {
                "instruction": "Analyze exercise requirements for optimal health span.",
                "input": "How much exercise is needed for maximum longevity benefits?",
                "output": "Optimal exercise for longevity includes:\n\n**Aerobic Exercise:**\n- 150-300 minutes moderate intensity (brisk walking, cycling) weekly\n- OR 75-150 minutes vigorous intensity (running, swimming) weekly\n- Studies show even 15 minutes daily reduces mortality risk by 14%\n- Maximum benefit plateaus around 300 minutes/week\n\n**Strength Training:**\n- 2-3 sessions weekly targeting all major muscle groups\n- Preserves muscle mass crucial for healthy aging (prevents sarcopenia)\n- Reduces fall risk and maintains metabolic health\n- Associated with 23% lower mortality risk\n\n**Flexibility and Balance:**\n- Yoga, tai chi, or stretching 2-3 times weekly\n- Particularly important after age 50\n- Reduces fall risk by 37%\n\n**High-Intensity Interval Training (HIIT):**\n- 2 sessions weekly of 20-30 minutes\n- Improves cardiovascular fitness and mitochondrial function\n- More time-efficient than moderate exercise\n\n**Key Findings:**\n- More isn't always better - excessive exercise can be counterproductive\n- Consistency matters more than intensity\n- Any movement is better than none\n- Combining aerobic, strength, and flexibility provides maximum benefit"
            },
            {
                "instruction": "Provide advice on sleep optimization for longevity.",
                "input": "Patient reports 5-6 hours sleep, difficulty falling asleep, age 52",
                "output": "Sleep is critical for longevity. Here's a comprehensive plan:\n\n**Immediate Actions:**\n1. Set consistent sleep/wake times (even weekends) - regulates circadian rhythm\n2. Create 30-minute wind-down routine before bed\n3. Keep bedroom cool (65-68°F), dark, and quiet\n\n**Sleep Hygiene:**\n- No screens 1 hour before bed (blue light suppresses melatonin by 50%)\n- Avoid caffeine after 2 PM (half-life 5-6 hours)\n- Limit alcohol (disrupts REM sleep and sleep architecture)\n- No large meals 3 hours before sleep\n- Consider magnesium supplement (400mg) - supports sleep quality\n\n**Daytime Habits:**\n- Get 30 minutes morning sunlight exposure (strengthens circadian rhythm)\n- Exercise regularly (but not within 3 hours of bedtime)\n- Manage stress through meditation or relaxation techniques\n- Avoid naps after 3 PM\n\n**Why It Matters:**\n- Chronic sleep deprivation (<7 hours) linked to:\n  - 12% increased all-cause mortality\n  - 48% higher cardiovascular disease risk\n  - Accelerated cognitive decline (2x Alzheimer's risk)\n  - Weakened immune function\n  - Increased inflammation\n\n**Optimal Sleep Duration:**\n- 7-9 hours for adults\n- Both too little (<6h) and too much (>9h) associated with higher mortality\n\nIf problems persist after 4 weeks, consult a sleep specialist to rule out sleep disorders like apnea."
            },
            {
                "instruction": "Assess longevity risk factors.",
                "input": "Profile: 38 years old, smokes 10 cigarettes daily, BMI 32, moderate exercise, good sleep",
                "output": "**Critical Risk Factors Identified:**\n\n1. **Smoking (HIGHEST PRIORITY)**\n   - Single most preventable cause of premature death\n   - Reduces lifespan by average 10 years\n   - Even 10 cigarettes daily increases mortality risk by 200%\n   - Immediate recommendation: comprehensive smoking cessation program\n   - Benefits begin within 24 hours of quitting:\n     * 1 year: heart disease risk drops by 50%\n     * 5 years: stroke risk equals non-smoker\n     * 10 years: lung cancer risk drops by 50%\n\n2. **Obesity (BMI 32)**\n   - Class I obesity increases mortality risk by 18%\n   - Raises risk of diabetes, heart disease, cancer\n   - Target: reduce BMI to 25-28 range (lose 30-40 lbs)\n   - Approach: combine caloric reduction (500 cal/day deficit) with existing exercise routine\n\n**Positive Factors:**\n- Young age (38) - excellent time to make changes, maximum benefit\n- Already exercising (maintain and build on this habit)\n- Good sleep (7-8 hours protective factor)\n\n**Action Plan Priority:**\n1. **URGENT**: Enroll in smoking cessation program\n   - Combination of medication (varenicline/bupropion) + counseling most effective (30% success rate)\n   - Consider nicotine replacement therapy\n   - Set quit date within 2 weeks\n\n2. **Nutrition consultation** for weight management\n   - Target 1-2 lbs weight loss per week\n   - Mediterranean or DASH diet approach\n\n3. **Increase exercise intensity** as fitness improves\n   - Add strength training 2x weekly\n   - Increase to 200-250 minutes cardio weekly\n\n4. **Annual health screenings**\n   - Blood pressure, lipids, glucose monitoring\n\n**Potential Impact:**\nAddressing these two factors could add 10-15 healthy years to your lifespan and significantly improve quality of life."
            },
            {
                "instruction": "Provide guidance on stress management for longevity.",
                "input": "Patient reports chronic work stress, poor work-life balance, age 41",
                "output": "**Stress and Longevity Connection:**\nChronic stress accelerates biological aging through:\n- Telomere shortening (cellular aging marker)\n- Elevated cortisol (increases inflammation)\n- Weakened immune function\n- Increased cardiovascular disease risk (40% higher)\n\n**Evidence-Based Stress Management Strategies:**\n\n**1. Mindfulness Meditation (Highest Evidence)**\n- 10-20 minutes daily meditation\n- Reduces cortisol by 25%\n- 8-week MBSR (Mindfulness-Based Stress Reduction) programs show significant benefits\n- Apps: Headspace, Calm, Insight Timer\n\n**2. Physical Activity**\n- 30 minutes exercise = natural stress relief\n- Releases endorphins, reduces cortisol\n- Yoga particularly effective (combines movement + mindfulness)\n\n**3. Social Connection**\n- Strong social ties reduce mortality risk by 50%\n- Schedule regular time with friends/family\n- Join community groups or activities\n\n**4. Work-Life Boundaries**\n- Set clear work hours (avoid email after hours)\n- Take all vacation days (unused vacation linked to higher mortality)\n- Practice saying \"no\" to non-essential commitments\n- Consider flexible work arrangements\n\n**5. Sleep Priority**\n- Stress and poor sleep create vicious cycle\n- Aim for 7-8 hours nightly\n- Sleep deprivation increases stress hormones\n\n**6. Nature Exposure**\n- 20 minutes in nature reduces cortisol significantly\n- \"Forest bathing\" (shinrin-yoku) shows measurable health benefits\n\n**7. Breathing Exercises**\n- 4-7-8 breathing technique\n- Box breathing (4-4-4-4)\n- Activates parasympathetic nervous system\n\n**Professional Support:**\n- Cognitive Behavioral Therapy (CBT) highly effective\n- Consider therapy if stress is overwhelming\n- Employee Assistance Programs (EAP) often free\n\n**Red Flags Requiring Immediate Attention:**\n- Persistent anxiety or depression\n- Sleep problems >2 weeks\n- Physical symptoms (chest pain, digestive issues)\n- Thoughts of self-harm\n\n**Expected Timeline:**\n- Immediate: breathing exercises, short walks\n- 2-4 weeks: meditation benefits become noticeable\n- 8-12 weeks: significant stress resilience improvement"
            },
            {
                "instruction": "Analyze the role of social connections in longevity.",
                "input": "How do social relationships affect lifespan and what's considered healthy?",
                "output": "**Social Connection and Longevity: The Evidence**\n\nSocial relationships have as strong an impact on mortality as:\n- Smoking 15 cigarettes/day\n- Alcohol abuse\n- Physical inactivity\n\n**Key Research Findings:**\n\n1. **Mortality Risk Reduction**\n   - Strong social ties reduce mortality risk by 50%\n   - Larger effect than many medical interventions\n   - Applies across age groups and cultures\n\n2. **Quality Over Quantity**\n   - Meaningful connections matter more than number of contacts\n   - 3-5 close relationships considered optimal\n   - Superficial connections provide minimal benefit\n\n3. **Mechanisms of Protection**\n   - Reduces stress hormones (cortisol, adrenaline)\n   - Strengthens immune function\n   - Encourages healthy behaviors\n   - Provides emotional support during challenges\n   - Gives sense of purpose and meaning\n\n**Optimal Social Connection Profile:**\n\n**Close Relationships (3-5 people):**\n- Family members or close friends\n- Weekly or more frequent contact\n- Can discuss personal matters\n- Provide mutual support\n\n**Regular Social Activities:**\n- Community involvement (volunteering, clubs)\n- Religious/spiritual community participation\n- Team sports or group exercise classes\n- Hobby groups or classes\n\n**Romantic Partnership:**\n- Married individuals live 3 years longer on average\n- Quality of relationship matters (conflictual relationships harmful)\n- Companionship and mutual support protective\n\n**Loneliness: The Silent Killer**\n- Chronic loneliness increases mortality risk by 26%\n- As harmful as smoking 15 cigarettes daily\n- Increases inflammation markers\n- Associated with cognitive decline\n\n**Action Steps to Improve Social Connection:**\n\n1. **Strengthen Existing Relationships**\n   - Schedule regular contact with close friends/family\n   - Be proactive in reaching out\n   - Practice active listening and empathy\n\n2. **Build New Connections**\n   - Join groups aligned with interests\n   - Volunteer in community\n   - Take classes or workshops\n   - Use meetup.com or similar platforms\n\n3. **Digital Balance**\n   - In-person interaction superior to digital\n   - Social media can increase loneliness if used passively\n   - Video calls better than text for maintaining relationships\n\n4. **For Introverts**\n   - Quality over quantity even more important\n   - Small group or one-on-one interactions fine\n   - Need for social connection universal, not frequency\n\n**Warning Signs of Social Isolation:**\n- Days without meaningful conversation\n- No one to call in emergency\n- Declining invitations regularly\n- Feeling persistently lonely\n\n**Blue Zones Insight:**\nAll five Blue Zones (longest-lived populations) share strong community ties and multi-generational interaction as common factor."
            },
            {
                "instruction": "Explain the importance of preventive health screenings.",
                "input": "What health screenings are most important for longevity at different ages?",
                "output": "**Evidence-Based Preventive Screenings by Age:**\n\n**Ages 18-39 (Young Adults):**\n- Blood Pressure: Every 2 years (annually if elevated)\n- Cholesterol: Every 5 years starting age 20\n- Diabetes Screening: Every 3 years if overweight/risk factors\n- Skin Cancer: Annual self-exams, dermatologist if risk factors\n- Dental: Every 6 months\n- Eye Exam: Every 2 years\n- Women: Pap smear every 3 years (age 21+), HPV co-test every 5 years (30+)\n- Men: Testicular self-exam monthly\n\n**Ages 40-49 (Middle Age):**\nAll above, PLUS:\n- Mammogram: Starting age 40-45 (annually or biennially)\n- Baseline Colonoscopy: Age 45 (earlier if family history)\n- Comprehensive Metabolic Panel: Annually\n- Thyroid Screening: Every 5 years (women)\n- Prostate Discussion: Age 45-50 (shared decision with doctor)\n\n**Ages 50-64 (Pre-Senior):**\nAll above, PLUS:\n- Colonoscopy: Every 10 years (or annual FIT test)\n- Low-Dose CT Lung Screening: Ages 50-80 if smoking history\n- Bone Density (DEXA): Women at menopause, men age 65\n- Shingles Vaccine: Age 50+\n- Annual Comprehensive Physical\n\n**Ages 65+ (Senior):**\nAll above, PLUS:\n- Annual Wellness Visits\n- Hearing Test: Every 3 years\n- Falls Risk Assessment: Annually\n- Cognitive Screening: As needed\n- Abdominal Aortic Aneurysm: One-time ultrasound (men 65-75 who smoked)\n- Pneumonia Vaccines: Age 65\n- Annual Influenza Vaccine\n\n**High-Impact Screenings (Proven to Reduce Mortality):**\n\n1. **Colonoscopy/FIT**\n   - Colorectal cancer screening reduces mortality by 30-50%\n   - Detection and removal of polyps prevents cancer\n   - Cost-effective and widely available\n\n2. **Blood Pressure Monitoring**\n   - Hypertension often asymptomatic\n   - Treatment reduces stroke risk by 40%, MI by 25%\n   - Can be monitored at home\n\n3. **Cholesterol/Lipid Panel**\n   - Identifies cardiovascular risk\n   - Statin therapy reduces mortality in high-risk individuals\n   - Modifiable through diet and medication\n\n4. **Diabetes Screening**\n   - Early detection enables intervention\n   - Prevents complications (blindness, kidney disease, amputation)\n   - Prediabetes reversible with lifestyle changes\n\n5. **Cancer Screenings**\n   - Breast (mammogram): Reduces mortality 20-30%\n   - Cervical (Pap/HPV): Near-elimination of cervical cancer possible\n   - Lung (LDCT): 20% mortality reduction in high-risk smokers\n\n**Important Considerations:**\n\n**Individual Risk Factors:**\n- Family history may warrant earlier/more frequent screening\n- Ethnicity affects some disease risks\n- Lifestyle factors modify screening recommendations\n\n**False Positives:**\n- All screenings have false positive rate\n- Benefits must outweigh risks of additional testing\n- Discuss with healthcare provider\n\n**Financial Access:**\n- Many preventive screenings covered 100% by insurance (ACA)\n- Community health centers offer low-cost options\n- Public health departments provide some screenings free\n\n**Personalization:**\n- Generic guidelines don't fit everyone\n- Discuss personal risk profile with physician\n- Shared decision-making for gray-area screenings (e.g., PSA testing)\n\n**Action Steps:**\n1. Know your family health history (3 generations)\n2. Establish care with primary care physician\n3. Create screening schedule based on age and risk\n4. Set calendar reminders for upcoming screenings\n5. Keep records of all test results\n6. Follow up on abnormal results promptly\n\n**Bottom Line:**\nPreventive screenings detect disease at earliest, most treatable stages. Combined with healthy lifestyle, they're cornerstone of longevity strategy."
            },
            {
                "instruction": "Provide guidance on healthy aging and maintaining independence.",
                "input": "What are the key strategies to maintain physical and cognitive function in older age?",
                "output": "**Healthy Aging: Maintaining Function and Independence**\n\n**Physical Function Strategies:**\n\n**1. Sarcopenia Prevention (Muscle Loss)**\n- Begins age 30, accelerates after 60\n- Lose 3-8% muscle mass per decade after 30\n- Impacts: mobility, balance, metabolism\n\n**Prevention:**\n- Resistance training 2-3x/week (ESSENTIAL)\n- Protein: 1.0-1.2g per kg body weight daily\n- Leucine-rich foods (eggs, dairy, meat)\n- Vitamin D (800-1000 IU daily or sunlight)\n- Stay active throughout the day\n\n**2. Balance and Fall Prevention**\n- Falls cause 90% of hip fractures\n- 1 in 3 adults 65+ fall annually\n\n**Prevention:**\n- Tai Chi classes (40% fall reduction)\n- Single-leg standing exercises (1 min each leg daily)\n- Remove home hazards (rugs, clutter)\n- Vision screening (cataracts, glaucoma)\n- Medication review (some increase fall risk)\n- Proper footwear (non-slip, supportive)\n\n**3. Cardiovascular Fitness**\n- Walk 30 minutes daily minimum\n- Include hills or stairs\n- Monitor heart rate (target: 50-70% max)\n- Swimming excellent low-impact option\n\n**4. Flexibility and Mobility**\n- Yoga or stretching daily\n- Maintains range of motion\n- Reduces injury risk\n- Improves quality of life\n\n**Cognitive Function Strategies:**\n\n**1. Cognitive Reserve Building**\n- Brain plasticity continues throughout life\n- \"Use it or lose it\" principle applies\n\n**Effective Activities:**\n- Learning new skills (language, instrument, hobby)\n- Reading and discussion\n- Puzzles and strategy games\n- Social engagement (see below)\n- Teaching or mentoring\n\n**2. Mediterranean Diet**\n- 30-40% lower Alzheimer's risk\n- Rich in omega-3, antioxidants\n- Olive oil, fish, vegetables, berries\n- Limit processed foods and sugar\n\n**3. Cardiovascular Health = Brain Health**\n- \"What's good for heart is good for brain\"\n- Control blood pressure (<120/80)\n- Manage cholesterol\n- Prevent/control diabetes\n- Each vascular risk factor increases dementia risk\n\n**4. Sleep Quality**\n- 7-8 hours essential for memory consolidation\n- Poor sleep linked to beta-amyloid accumulation (Alzheimer's)\n- Treat sleep apnea if present\n\n**5. Hearing Protection**\n- Hearing loss linked to accelerated cognitive decline\n- Use hearing aids if needed (reduces dementia risk)\n- Protect ears from loud noise\n\n**Social Engagement:**\n- Strong predictor of healthy aging\n- Reduces dementia risk by 50%\n- Provides sense of purpose\n- Encourages physical and cognitive activity\n\n**Activities:**\n- Volunteering\n- Community groups\n- Religious/spiritual community\n- Intergenerational programs\n- Continued work (part-time if desired)\n\n**Medical Management:**\n\n**Medication Review:**\n- Polypharmacy increases fall and confusion risk\n- Annual review with physician\n- Eliminate unnecessary medications\n- Watch for anticholinergic drugs (impair cognition)\n\n**Chronic Disease Management:**\n- Diabetes control (prevents complications)\n- Hypertension management\n- Osteoporosis screening and treatment\n- Depression screening (common, treatable)\n\n**Supplements to Consider:**\n- Vitamin D (most older adults deficient)\n- Vitamin B12 (absorption decreases with age)\n- Calcium (if dietary intake insufficient)\n- Omega-3 (if not eating fish regularly)\n*Always discuss with physician*\n\n**Lifestyle Factors:**\n\n**1. Purpose and Meaning**\n- Strong sense of purpose extends lifespan 7 years\n- Ikigai (Japanese concept)\n- Set goals and pursue passions\n- Contribute to others\n\n**2. Stress Management**\n- Chronic stress accelerates aging\n- Meditation, breathing exercises\n- Maintain perspective\n- Seek help for depression/anxiety\n\n**3. Avoid Harmful Substances**\n- No smoking (quit at any age provides benefit)\n- Limit alcohol (0-1 drink daily max)\n- Avoid unnecessary medications\n\n**Home Environment Modifications:**\n- Good lighting throughout\n- Grab bars in bathroom\n- Non-slip surfaces\n- Clutter-free pathways\n- Items at accessible height\n- Emergency alert system\n\n**Planning for Future:**\n- Advance directives\n- Power of attorney (medical, financial)\n- Long-term care insurance consideration\n- Discuss wishes with family\n\n**Warning Signs Requiring Attention:**\n- Unexplained weight loss\n- Recurrent falls\n- Memory problems affecting function\n- Social withdrawal\n- Difficulty with daily activities (ADLs)\n- Depression or mood changes\n\n**Action Plan:**\n\n1. **Now (Any Age):**\n   - Start strength training\n   - Establish healthy diet\n   - Build social network\n   - Engage in lifelong learning\n\n2. **Age 50+:**\n   - Intensify fall prevention\n   - Cognitive activities priority\n   - Regular medical monitoring\n\n3. **Age 65+:**\n   - Home safety assessment\n   - Medication review\n   - Social engagement maintenance\n   - Regular physical and cognitive assessment\n\n**Blue Zones Lessons:**\nWorld's longest-lived people share:\n- Natural movement throughout day\n- Plant-based diet\n- Strong community ties\n- Sense of purpose\n- Stress reduction practices\n- Moderate alcohol only\n\n**Bottom Line:**\nHealthy aging requires proactive approach. Combined physical, cognitive, and social strategies provide greatest benefit. Never too late to start - improvements possible at any age."
            }
        ]

        return examples

    def save_dataset(self, examples: List[Dict], filename: str = "health_longevity_train.json"):
        output_path = self.output_dir / filename
        with open(output_path, 'w') as f:
            json.dump(examples, f, indent=2)
        print(f"Dataset saved to {output_path}")

        formatted_examples = self.format_for_phi3(examples)
        formatted_path = self.output_dir / f"formatted_{filename}"
        with open(formatted_path, 'w') as f:
            json.dump(formatted_examples, f, indent=2)
        print(f"Formatted dataset saved to {formatted_path}")

    def load_custom_dataset(self, filepath: str) -> List[Dict]:
        """
        Load and convert your custom health dataset.
        Adapt this method based on your dataset format.
        """
        with open(filepath, 'r') as f:
            raw_data = json.load(f)

        examples = []
        for item in raw_data:
            example = self.create_training_example(
                instruction=item.get('instruction', ''),
                input_text=item.get('input', ''),
                output_text=item.get('output', '')
            )
            examples.append(example)

        return examples


def main():
    preparator = HealthDatasetPreparator()

    print("Creating sample health and longevity dataset...")
    examples = preparator.create_sample_dataset()
    preparator.save_dataset(examples)

    print(f"\nCreated {len(examples)} training examples")
    print("\nTo use your own dataset:")
    print("1. Format your data as JSON with 'instruction', 'input', and 'output' fields")
    print("2. Use load_custom_dataset() method to load your data")
    print("3. Follow the fine-tuning guide in fine_tune_guide.md")


if __name__ == "__main__":
    main()
