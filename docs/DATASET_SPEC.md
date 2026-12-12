# docs/DATASET_SPEC.md

# Dataset and data generation specification

## Contract
CSV `data/raw/students.csv`; UTF-8; one row per profile. Target `career` is one of the exact ten catalog names. Optional `student_id` is metadata only. Fifteen features: three numeric scores, eight ordinal skills and four categorical preferences. The machine-readable field definitions are in config/schema.json.

| Field | Allowed values |
|---|---|
| math_score, science_score, english_score | Numeric 0–100 inclusive |
| programming_skill, analytical_skill, communication_skill, creativity_skill | Integer 1–5 |
| leadership_skill, teamwork_skill, attention_to_detail, business_skill | Integer 1–5 |
| interest_area | Technology; Business; Creative Arts; Healthcare; Engineering |
| preferred_activity | Coding; Analyzing Data; Designing; Helping People; Organizing; Building Systems |
| work_style | Independent; Team-based; Mixed |
| work_environment | Office; Remote; Laboratory; Field; Flexible |
| career | Software Engineer; Data Analyst; Data Scientist; Cybersecurity Analyst; UI/UX Designer; Business Analyst; Digital Marketing Specialist; Project Coordinator; Healthcare Administrator; Mechanical Engineer |

Labels represent fields to explore rather than verified future outcomes. This is a single-label classification prototype; top-three scores rank its classes, not three independently validated suitability labels.

## Default synthetic generator
Use NumPy default_rng with seed 42. Generate 3,000 profiles initially. Commit the generator and its configuration. Avoid templates with a fixed target-defining field or explicitly encoding the target in a feature.

Implement a documented, transparent scoring generator:
1. Sample preferences independently from the schema categories with nonzero probability for every category.
2. Generate mildly correlated academic scores from a shared aptitude component plus independent noise; clip 0–100. Generate skills with shared weak factors and independent noise, round and clip 1–5. Avoid drawing features directly from the eventual class label.
3. Normalize scores to 0–1; map skills with (value−1)/4.
4. Compute ten noisy career scores using the fixed weighted profiles below. Unlisted numeric feature weights are zero. Add preference bonuses: +0.15 for the listed interest match; +0.10 for listed activity match. No work-style/environment bonus by default: they serve as exploratory inputs and may have weak/no learned predictive value. State this in the data card.
5. Add independent normal noise with sigma 0.12 (blueprint default; this build uses 0.05, see DATA_CARD.md) to every career score and assign the argmax career. Do not save score vectors, logits or target-related internals in training features.
6. Audit class counts. Require >=100 rows per class in the final demo dataset. If needed, generate additional candidates deterministically until each class has 300 accepted rows; cap attempts at 200,000 and fail clearly if unmet. This label-stratified acceptance produces an artificial balanced class distribution; disclose it. Shuffle accepted rows using the seeded RNG.
7. Inject approximately 1% missing feature cells only after assigning targets to exercise imputation. Never blank labels. Do not intentionally insert invalid values into the final training file; use separate fixtures for validation tests.
8. Record seed, algorithm/config version, date, row counts, missingness and SHA-256 hashes in a generation manifest.

### Generator score weights (sum numeric weights to 1 per career)
| Career | Numeric weights | Interest | Activity |
|---|---|---|---|
| Software Engineer | programming .45, analytical .25, math .20, detail .10 | Technology | Coding |
| Data Analyst | analytical .35, math .30, detail .20, business .15 | Business | Analyzing Data |
| Data Scientist | math .30, analytical .30, programming .25, science .15 | Technology | Analyzing Data |
| Cybersecurity Analyst | analytical .30, programming .30, detail .30, math .10 | Technology | Building Systems |
| UI/UX Designer | creativity .45, communication .25, detail .15, teamwork .15 | Creative Arts | Designing |
| Business Analyst | business .35, analytical .25, communication .25, english .15 | Business | Analyzing Data |
| Digital Marketing Specialist | creativity .30, communication .30, business .25, english .15 | Business | Designing |
| Project Coordinator | leadership .35, teamwork .30, communication .25, detail .10 | Business | Organizing |
| Healthcare Administrator | communication .25, detail .25, business .25, teamwork .15, science .10 | Healthcare | Helping People |
| Mechanical Engineer | science .35, math .30, analytical .20, detail .15 | Engineering | Building Systems |

Aliases in this table map to full schema names (programming→programming_skill, analytical→analytical_skill, math→math_score, detail→attention_to_detail, etc.). Implement an explicit mapping, not string guessing. This heuristic is a demonstration data assumption, not sourced occupational science.

## Cleaning and validation
- Required columns: fifteen features plus career. Optional student_id is ignored in X. Reject unknown extra columns unless explicitly declared metadata in configuration.
- Strip whitespace around string values, canonicalize only documented case/whitespace variants, and convert blank features to missing values.
- Parse numeric values; reject nonnumeric tokens, infinities, out-of-range scores and nonintegral skills. Allow missing features for pipeline imputation; reject columns that are entirely missing.
- Reject missing/unknown target labels and unknown nonblank categories. Pipeline handle_unknown='ignore' is a robustness fallback, not permission for invalid UI values.
- Drop exact duplicate training rows excluding ID. Detect identical feature profiles with conflicting labels; exclude those profiles from all splits and report counts, rather than leaking them across splits.
- Fail if fewer than ten classes remain or any class has fewer than ten records. Report class counts and cleaning actions.
- Save structurally cleaned raw-valued `data/processed/students_clean.csv`, not globally fitted encoded/scaled features.

## Real data migration
Use `--input path/to/real.csv --source real --provenance path/to/provenance.json`. Require provenance with source URL or collection method, license/permission, label meaning, collection date, population and limitations. Never mark data as real merely because a file was uploaded. Labels must be justified; “current occupation” is not automatically “suitable career.” Confirm schema mapping and class compatibility. Do not merge synthetic and real rows silently. Repeated students require group-level splitting; if identifiers reveal repeated observations, implement group-safe splits or reject the import until supported. Keep the default demo operational if no suitable real data exists.
