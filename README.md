# AI-Based Student Career Recommendation System

Local Python/Streamlit educational project: a supervised classifier (Decision Tree / Random Forest / KNN vs. dummy baseline) ranks ten career fields from fifteen student-profile inputs. **Default data is synthetic**; results do not validate real career suitability. No cloud, paid API or account is needed.

## Setup (macOS, from the repository root)
```bash
python3.11 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt -r requirements-dev.txt
python -m pip install -e .
python -m career_advisor.generate_data --rows 3000 --seed 42 --output data/raw/students.csv
python -m career_advisor.train --input data/raw/students.csv --source synthetic --seed 42
python -m pytest -q
python -m streamlit run app.py
```
A trained demo run is already included in `models/` and `reports/`. Training takes about a minute.

## Real data
`python -m career_advisor.train --input real.csv --source real --provenance provenance.json` (provenance needs: source_url_or_collection_method, license_or_permission, label_meaning, collection_date, population, limitations). Repeated `student_id`s are rejected.

## Layout
`app.py` · `src/career_advisor/` (schema, data, generate_data, pipelines, train, evaluation, inference, catalog, ui/) · `config/` · `data/` · `models/` · `reports/` (metrics, figures, `PROJECT_REPORT.md`) · `notebooks/` (run in order 01–03) · `tests/` · `docs/` (specs) · `DATA_CARD.md` · `MODEL_CARD.md` · `IMPLEMENTATION_STATUS.md`

Submitted profiles are never stored; the app never trains or accepts uploads.
# CareerCompass
