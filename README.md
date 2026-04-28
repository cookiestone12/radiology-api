
# Radiology Relevance API

## Endpoint
POST /predict

## Run locally
pip install -r requirements.txt
uvicorn main:app --reload

## Docker
docker build -t radiology-api .
docker run -p 8000:8000 radiology-api

## Output format
{
  "predictions": [
    {
      "case_id": "...",
      "study_id": "...",
      "predicted_is_relevant": true/false
    }
  ]
}
