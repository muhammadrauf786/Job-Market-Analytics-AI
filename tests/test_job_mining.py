import pytest
from src.skill_extractor import SkillExtractor

def test_extractor_no_key():
    extractor = SkillExtractor()
    extractor.client.api_key = None
    res = extractor.extract_skills_batch(["Looking for Python dev."])
    assert len(res) == 1
    assert "Python" in res[0]
