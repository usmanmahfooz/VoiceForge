"""Guard the HTML/JavaScript wiring used by the studio navigation."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
STATIC = ROOT / "static"


def test_page_scripts_target_real_html_sections():
    html = (STATIC / "index.html").read_text(encoding="utf-8")
    for section in ("studio", "voices", "batch", "clone"):
        script = (STATIC / "js" / "pages" / f"{section}.js").read_text(encoding="utf-8")
        page_id = f"page-{section}"
        assert f'id="{page_id}"' in html
        assert f"getElementById('{page_id}')" in script


def test_navbar_logo_exists():
    js = (STATIC / "js" / "components" / "navbar.js").read_text(encoding="utf-8")
    paths = re.findall(r'src="/static/([^"]+)"', js)
    assert paths and all((STATIC / path).is_file() for path in paths)
