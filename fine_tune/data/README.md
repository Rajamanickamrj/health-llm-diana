# Dataset Directory

Place your health training datasets here.

## Format

Datasets should be in JSON format:

```json
[
  {
    "instruction": "Your task description",
    "input": "Context or question",
    "output": "Expected response"
  }
]
```

## Generate Sample Dataset

Run: `python fine_tune/prepare_data.py`

This will create `health_longevity_train.json` with sample health and longevity examples.

## Recommended Health Datasets

1. **NHANES** - National Health and Nutrition Examination Survey
2. **BRFSS** - Behavioral Risk Factor Surveillance System  
3. **HealthSearchQA** - Health question-answer pairs
4. **MedQA** - Medical question answering
5. **PubMedQA** - Biomedical research Q&A

See main README.md for dataset links and usage guidelines.
