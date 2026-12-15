"""Career catalog: descriptions and learning actions (educational guidance only)."""
from __future__ import annotations

import json
from functools import lru_cache

from . import schema as S


# EXPLAIN: Read config/careers.json from disk (descriptions, core skills, learning actions).
@lru_cache(maxsize=1)
def _load() -> dict:
    return json.loads((S.CONFIG_DIR / "careers.json").read_text(encoding="utf-8"))


# EXPLAIN: Return the career catalog and check it matches the 10 careers in the schema; fails early if the file is incomplete.
def load_catalog() -> dict:
    """Return {career: {description, core_skills, learning_actions}} for exactly the ten labels."""
    careers = _load()["careers"]
    expected = S.career_names()
    if sorted(careers) != sorted(expected):
        raise ValueError("config/careers.json does not match the careers in config/schema.json.")
    for name, entry in careers.items():
        if not entry["description"] or len(entry["learning_actions"]) != 3 or not entry["core_skills"]:
            raise ValueError(f"Catalog entry for '{name}' is incomplete.")
    return careers


# EXPLAIN: Return the disclaimer text stored in the catalog file.
def catalog_note() -> str:
    return _load()["note"]


# EXPLAIN: Put any raw value on one 1-5 scale (0-100 subject scores are converted) so skills can be compared fairly.
def skill_level(feature: str, value: float) -> float:
    """Map a raw value onto the 1-5 scale (scores 0-100 -> 1-5) for gap comparison."""
    return 1 + 4 * value / 100 if feature in S.numeric_columns() else float(value)


# EXPLAIN: Find the career's core skills where the student is below level 4, weakest first. Heuristic advice, not a model output.
def skills_to_develop(career: str, profile: dict, max_items: int = 3, target: float = 4.0) -> list[dict]:
    """Catalog core skills where the self-rating is below level 4, lowest first."""
    gaps = []
    for feat in load_catalog()[career]["core_skills"]:
        level = skill_level(feat, profile[feat])
        if level < target:
            gaps.append({"skill": feat, "label": S.field_label(feat), "your_value": profile[feat], "level_equivalent": round(level, 2)})
    gaps.sort(key=lambda g: (g["level_equivalent"], g["skill"]))
    return gaps[:max_items]


# EXPLAIN: List the career's core skills the student rated 4 or higher. Context only, not an explanation of the model.
def strengths_for(career: str, profile: dict, target: float = 4.0) -> list[str]:
    """Catalog core skills the student rated at level 4+ (heuristic context, not a model explanation)."""
    return [S.field_label(f) for f in load_catalog()[career]["core_skills"] if skill_level(f, profile[f]) >= target]
