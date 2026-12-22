from pathlib import Path


def test_page():
    assert "<title>LOW</title>" in Path("index.html").read_text()
