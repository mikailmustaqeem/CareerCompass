# README.md

# Student Career Advisor — Claude Code build package

## What this package is
An implementation-ready specification for the four-member Python machine learning project “AI-Based Student Career Recommendation System.” This is a documentation and configuration starter, not a completed or trained application. No model results have been invented. The earlier presentation was unavailable; this specification follows the proposal supplied in chat and makes new implementation decisions explicit.

## Start with Claude Code
1. Extract this folder into your local development directory.
2. Open a terminal in this folder and start Claude Code (`claude`, if already installed).
3. Paste the complete contents of `START_HERE_CLAUDE_PROMPT.md`.
4. Let Claude implement, run, and verify each phase. Review `docs/ACCEPTANCE_TESTS.md` against the actual application.
5. Read the generated setup instructions in the app's README and run the commands locally.

Do not supply cloud credentials: this app needs no paid APIs, Google Cloud, LLM service, database, or external account. It runs locally with Python and Streamlit. Initial package installation needs internet access.

## Reading order
- CLAUDE.md: permanent implementation rules and definition of done.
- docs/PRODUCT_SPEC.md: functionality and interface.
- docs/DATASET_SPEC.md: exact schema, synthetic generator and real-data migration.
- docs/ML_SPEC.md: training, fair comparison and evaluation.
- docs/ARCHITECTURE.md: files, interfaces, artifact contracts and commands.
- docs/ACCEPTANCE_TESTS.md: verifiable completion requirements.
- docs/PROJECT_REPORT_TEMPLATE.md: academic report with evidence placeholders.
- docs/TEAM_AND_PRESENTATION.md: four-member responsibilities, demo and viva.
- config/: machine-readable starting schema and career catalog.

## Final implementation scope
Ten career categories, fifteen model inputs, Decision Tree / Random Forest / KNN comparison, a dummy baseline, a Streamlit recommendation interface, top-three scores, career descriptions, skill-development suggestions, downloadable results, evaluation charts, three notebooks and reproducible training.

Default data is clearly labeled synthetic demonstration data. A trained model learns synthetic labeling assumptions, not validated career suitability. A real-data import path must exist, with explicit provenance and validation.
