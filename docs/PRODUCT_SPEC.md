# docs/PRODUCT_SPEC.md

# Product requirements and interface

## Goal and audience
Help students explore potential career fields using academic scores, self-reported skills and interests. Demonstrate supervised multiclass classification for a four-person machine learning course project. Recommendations are exploratory guidance, not admissions, hiring or psychometric decisions.

## User journey
Open app → understand demonstration status → complete fifteen-field profile → submit once → receive three ranked suggestions → inspect skills and optional learning actions → optionally download results. Users can also explore career information and model evaluation.

## Required screens
### 1. Career Advisor
- Title, short purpose and always-visible synthetic/real-data provenance badge.
- Notice: “Educational prototype. Suggestions reflect patterns in the training data and are not definitive career decisions.”
- A Streamlit form grouped into Academic performance, Skills, and Preferences.
- Academic inputs: mathematics, science and English scores, each 0–100.
- Eight skills: programming, analytical thinking, communication, creativity, leadership, teamwork, attention to detail, business aptitude. Integer 1–5 with scale legend: 1 beginner/low self-rating; 3 developing; 5 strong self-rating. These are not validated psychological measurements.
- Four select boxes: interest area, preferred activity, work style and work environment. Initially show a “Select…” placeholder; require explicit choices. Exclude placeholder from schema categories.
- Numeric defaults may be 50 for scores and 3 for skills; explain they are editable examples.
- Submit button: Get career suggestions. Validate on submit. Invalid input yields a precise field error without a traceback.
- Three result cards with rank, career, model score %, description, core skills and exploratory learning actions.
- A top-three bar chart and optional expandable full ten-class score table.
- Explain that the three scores need not sum to 100%, because they are drawn from all ten classes. Never renormalize only the top three.
- “Why explore this?” uses catalog requirements and the user's self-reported strengths, clearly labeled heuristic context, not a model explanation or causal reasoning.
- “Skills to develop” compares skill ratings against catalog guidance. Do not infer ability from protected traits or assert a student is unsuitable.
- Download a UTF-8 JSON result including profile, suggestions, raw model scores, model/run ID, provenance and disclaimer. Generate in memory; do not save submissions on the server.
- Clear/reset button removes prior profile/result from session state.
- Optional three sample profile buttons populate fields without immediately submitting. They are illustrations, not guaranteed career outcomes.

### 2. Career Explorer
Search/select among ten careers. Show descriptions, foundational skills and three practical learning activities per career. No invented salary, demand statistics, placement rates or external certifications.

### 3. Model Evaluation
Load generated metrics, never hardcode results. Show dataset source, row/class counts, split, seed, selection metric, winning model, CV macro-F1 mean/std for all models and dummy baseline. Show holdout accuracy and macro/weighted precision, recall and F1. Include per-class support, raw and row-normalized confusion matrices, model-comparison chart and top-three accuracy. Separate CV selection results from holdout descriptive comparison.

### 4. About & Methodology
Show workflow, synthetic labeling assumptions, data limitations, uncalibrated-score explanation, no server-side profile storage, member responsibilities and data/model cards. Do not call the model an LLM or suggest online learning.

## Visual design
Clean academic dashboard; light neutral background, dark readable text, one blue/teal accent, spacious form groups and three consistent recommendation cards. Prefer native Streamlit components. Add a responsive sidebar; cards stack on narrow layouts. Never rely solely on color to identify rank/model. Use labeled plots, readable ticks and accessible contrast. Handle missing artifacts with exact training command and disable prediction.

## Non-goals
Accounts, payment, Google Cloud deployment, chatbot, live job scraping, CV uploads, personality diagnosis, recommendation guarantees and automatic model training in UI are excluded.
