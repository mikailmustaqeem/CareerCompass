# Career Compass: Project Explainer

An AI-based student career recommendation demo built with Python, scikit-learn and Streamlit.

> **Important:** the training data is **synthetic**. Every accuracy figure below measures how well the model recovers the rules used to generate that data. It does not show how well the model would advise real students.

---

## 1. What it is
Career Compass takes a student's profile (**15 inputs**) and ranks **ten career fields** using a trained scikit-learn model. It shows the top three as suggestions, with descriptions and learning ideas.

It is an educational demo of a complete machine-learning workflow: data, training, evaluation, saving the model, serving it in an app, testing and documentation. It is not a validated career advisor.

**The 15 inputs:** 3 subject scores (maths, science, English; 0-100), 8 skill self-ratings (1-5), and 4 choices (interest area, preferred activity, work style, work environment).

**The 10 careers:** Software Engineer, Data Scientist, Data Analyst, Cybersecurity Analyst, UI/UX Designer, Business Analyst, Digital Marketing Specialist, Project Coordinator, Healthcare Administrator, Mechanical Engineer.

---

## 2. How the machine learning works

### Data
A generator script creates **3,000 synthetic students** (300 per career):
1. It draws the 15 inputs for each student.
2. Each career has a hand-written weighted formula over those inputs, plus bonuses when the student's interest area or activity matches.
3. A small amount of random noise is added to each career's score.
4. The highest-scoring career becomes the label.
5. About 1% of cells are blanked afterwards, so the pipeline must handle missing values.

Work style and work environment are collected but have no effect on the labels.

### Training
- **Split:** 80/20 stratified, giving 2,400 training rows and 600 holdout rows.
- **Candidates:** Decision Tree, Random Forest, KNN, Logistic Regression, plus a dummy baseline that predicts at chance.
- **Pipelines:** each model is one scikit-learn Pipeline (imputing, one-hot encoding, scaling where needed, then the classifier). Everything is fitted only on training folds, so nothing leaks from the test data.
- **Tuning:** a grid search with 5-fold stratified cross-validation, scored on macro-F1.
- **Selection:** the winner is chosen by **cross-validation only, never by test results**.

### Results (holdout, 600 profiles)

| Model | Accuracy |
|---|---|
| **Logistic Regression (selected)** | **87.0%** |
| Random Forest | 63.5% |
| KNN | 55.0% |
| Decision Tree | 46.2% |
| Dummy baseline | 10.0% |

The selected model also scores **0.870 macro-F1** and **99.2% top-three accuracy**.

- **Top-three accuracy** means the true career is among the model's three highest-scored careers. Chance level for that is 30%.
- **Why Logistic Regression wins:** the labels come from weighted linear sums, which is exactly the shape a linear model fits.

### Saved artifacts
The whole pipeline is saved as `models/career_model.pkl`, next to `model_metadata.json` (checksums, scikit-learn version, parameters), `reports/metrics.json`, the comparison table and charts. The app reads these same files and never retrains.

---

## 3. How honest is 87%?
- Accuracy rose from about 35% to 87% mainly because the label noise in the generator was lowered (0.12, then 0.05, then 0.01) and Logistic Regression was added. Lowering noise makes the data more predictable, not more realistic.
- Checks run:
  - **New random seeds:** 88-89% accuracy, so it is not a lucky split.
  - **Noisier labels:** accuracy dropped to 65% (noise 0.05) and 42% (noise 0.12).
  - **Shuffled labels:** accuracy fell to 12.7% against a 10% chance level, so there is no leakage.
- Alternatives tried (neural net, gradient boosting, interaction features) were no better than Logistic Regression in cross-validation.
- **87% means "the model recovers the generator's rules".** Real-world accuracy is unknown.

---

## 4. The app, page by page
The layout is a fixed purple sidebar plus a sticky top bar with the page title and a single "Start assessment" button. The font is Outfit throughout, with hover and transition animations on cards, links and buttons.

### Dashboard
- Four stat cards: subject average, skills rated 4 or above, interest choices, and top match. They read your real inputs and results, and show a dash or "Not yet" before you submit.
- A ranked table of how all ten career fields scored, with the top field highlighted.
- A "Your next step" card that changes with progress: build a profile, update stale suggestions, or explore your top match.
- A "Recommended for you" list of your top three with "Model score" chips, and your top skill ratings.

*Demonstrates:* connecting live model output to a UI and handling empty and changed states.

### Assessment
- A three-step flow: subjects, skills, interests.
- Each step validates before you continue. There is a marks-to-percentage converter and sample profiles to try.
- Interests are chosen with clickable chips. Interest area and preferred activity allow several choices: the app scores every pairing with the same saved model and averages the scores (the model itself was trained on one choice at a time).
- Answers are kept in Streamlit session state only. Nothing is saved to disk.

*Demonstrates:* input validation, multi-step forms with state, and data that matches the model's exact feature schema.

### Recommendations
- The saved pipeline scores all ten careers for your profile.
- The top three appear as cards with circular "Model score" rings and learning actions. Results can be downloaded as JSON.
- Scores are labelled uncalibrated and are not probabilities of success. If your profile changes after submitting, a warning says the shortlist is out of date.

*Demonstrates:* inference with a persisted pipeline and honest presentation of model output.

### Explore careers
- A searchable, filterable grid of the ten fields, all the same height.
- Each field has a detail page with a breadcrumb back link, a banner, foundational skills, numbered learning steps and next actions.
- Content comes from `config/careers.json`.

*Demonstrates:* a content catalog separate from the model, and drill-down navigation.

### About project
Plain-language sections on how it works, the dataset and scope, and the models and their limits.

### Model performance (hidden from the menu for now)
Still available at `/performance`. It shows accuracy, macro-F1, top-three accuracy, the model comparison chart, the confusion matrix and run details.

---

## 5. Why Streamlit
- **Python end to end:** the model, preprocessing and UI live in one language and one process. The saved pipeline loads directly, with no separate API.
- **Fast to build:** widgets, forms, charts and session state are built in, which suits a student ML project.
- **Free deployment:** Streamlit Community Cloud hosts it and redeploys on every push to GitHub. Vercel cannot host Streamlit.
- **Testable:** Streamlit's `AppTest` lets pytest drive the real UI without a browser.
- **Trade-offs:**
  - Custom styling needs CSS overrides tied to Streamlit's internals.
  - The script reruns on every interaction, so state must be managed carefully.
  - It is not built for large multi-user products. A React front end with a FastAPI back end would suit that better.

---

## 6. Engineering and safety choices
- **Leak-proof training:** all fitted transforms live inside the pipeline.
- **Model chosen without the test set.**
- **Safe loading:** the app checks checksums and the scikit-learn version, and shows a clear message instead of retraining if artifacts are missing.
- **Privacy:** no names or emails are collected, and nothing is stored.
- **Wording:** "Model score" is used throughout, never "probability of success".
- **Tests:** 39 pytest tests cover schema, data generation, training, inference and the app flow.
- **Documentation:** `DATA_CARD.md`, `MODEL_CARD.md`, `IMPLEMENTATION_STATUS.md` and `UI_IMPLEMENTATION_REPORT.md`.

---

## 7. Limitations
- No real student data, user study or fairness study has been done. A real-data import path exists (`--source real` with a provenance file) but is unused.
- The ten careers and their weights are demonstration assumptions, not occupational research.
- Work style and work environment have no influence on the labels.
- The model's scores can look extreme (for example 99% for the top career) because the synthetic data is easy, not because the model is that sure about real students.

---

## 8. Run it yourself
```
python -m venv .venv && source .venv/bin/activate
python -m pip install -r requirements.txt -r requirements-dev.txt
python -m pip install -e .
python -m streamlit run app.py
```
A trained run is already included in `models/` and `reports/`. To regenerate the data and retrain (about a minute):
```
python -m career_advisor.generate_data --rows 3000 --seed 42 --output data/raw/students.csv
python -m career_advisor.train --input data/raw/students.csv --source synthetic --seed 42
```
To run the tests: `python -m pytest -q`.
