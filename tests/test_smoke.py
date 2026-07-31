from pathlib import Path

def test_repository_structure():
    assert Path("README.md").exists()
    assert Path("src/pipeline.py").exists()
