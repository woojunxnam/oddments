from pathlib import Path
from scripts.check_study_hub import check

def test_study_hub_navigation():
    check(Path(__file__).resolve().parents[1] / "site")
