
# Experiments & Approach

## Baseline
Implemented a lightweight lexical overlap heuristic between current examination text and previous examination text. If token overlap exceeds a small threshold, the prior exam is marked relevant.

## Why this baseline
- Fast, deterministic, and avoids API latency issues.
- Suitable as a fallback for time-constrained evaluation environments.
- No external dependencies or model inference required.

## Limitations
- Does not understand clinical semantics.
- Sensitive to wording differences and synonyms.
- Ignores imaging modality, time gaps, and structured metadata.

## Next Steps / Improvements

### 1. Embedding-based similarity
Replace keyword overlap with transformer embeddings (e.g., sentence-BERT) and cosine similarity thresholding.

### 2. LLM-based ranking
Batch previous exams per case and prompt an LLM to rank relevance, as suggested in instructions.

### 3. Structured feature engineering
Incorporate:
- time difference between studies
- modality (CT, MRI, X-ray)
- anatomical region similarity

### 4. Caching layer
Cache embeddings or LLM outputs keyed by (case_id, study_id) to avoid recomputation.

### 5. Two-stage pipeline
- Stage 1: cheap filter (heuristic or embeddings)
- Stage 2: LLM refinement on borderline cases

## Deployment
Deployable via Render, Railway, or Fly.io using Docker.
