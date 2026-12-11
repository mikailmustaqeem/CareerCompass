import pytest

from career_advisor import generate_data
from career_advisor.inference import load_artifacts
from career_advisor.train import train_and_evaluate


@pytest.fixture(scope="session")
def trained(tmp_path_factory):
    """Small end-to-end run (40 rows/class) reused by all tests that need artifacts."""
    root = tmp_path_factory.mktemp("proj")
    csv = root / "data" / "raw" / "students.csv"
    generate_data.main(["--rows", "400", "--seed", "7", "--output", str(csv)])
    summary = train_and_evaluate(csv, "synthetic", 42, root=root, verbose=False)
    bundle = load_artifacts(root / "models", root / "reports")
    return root, summary, bundle


GOOD = dict(math_score=70, science_score=60, english_score=80, programming_skill=4, analytical_skill=4, communication_skill=3,
            creativity_skill=3, leadership_skill=2, teamwork_skill=3, attention_to_detail=4, business_skill=2,
            interest_area="Technology", preferred_activity="Coding", work_style="Mixed", work_environment="Office")


@pytest.fixture
def good_profile():
    return dict(GOOD)
