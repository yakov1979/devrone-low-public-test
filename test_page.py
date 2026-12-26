from pathlib import Path


def test_page():
    root = Path("index.html").read_text(encoding="utf-8")
    assert "<title>LOW</title>" in root
    assert 'http-equiv="refresh" content="0; url=web/index.html"' in root
    assert '<form action="web/index.html">' in root
    page = Path("web/index.html").read_text(encoding="utf-8")
    assert "<title>LOW</title>" in page
    assert "<h1>LOW</h1>" in page
    assert "<button>Start</button>" in page
