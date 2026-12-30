"""Official owner-provided NEXUSENA SVG identity appears consistently in the live UI.

The artwork was verified byte-for-byte against the approved private Drive pack.
No browser/network access or SVG alterations are required in this test.
"""
from __future__ import annotations

import hashlib
import importlib
import sys
from pathlib import Path
from xml.etree import ElementTree as ET

from fastapi.testclient import TestClient

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
app = importlib.import_module("webapp.main").app
SHA256 = {
    "docs/assets/nexusena-official-midnight.svg": "a9484455fdb854977bd62c84a583573f61e5a9875ebc864c95aafe3f662d0317",
    "docs/assets/nexusena-official-transparent.svg": "8dc9b07958e30bae37672d9e3de22f82b018182e69b0823628e6e6f3fd26c8d8",
    "docs/assets/nexusena-official-mark.svg": "dee79f9dc80fc41333eba8066dab07dfae54cc97c289e3b48bda812647b6ce77",
    "webapp/static/seo/favicon.svg": "dee79f9dc80fc41333eba8066dab07dfae54cc97c289e3b48bda812647b6ce77",
}


def test_official_brand_vectors_match_owner_approved_source_bytes() -> None:
    for path, expected_hash in SHA256.items():
        svg_bytes = (ROOT / path).read_bytes()
        assert hashlib.sha256(svg_bytes).hexdigest() == expected_hash
        root = ET.fromstring(svg_bytes)
        assert root.tag == "{http://www.w3.org/2000/svg}svg"
    assert (ROOT / "docs/assets/nexusena-official-mark.svg").read_bytes() == (
        ROOT / "webapp/static/seo/favicon.svg"
    ).read_bytes()


def test_official_icon_replaces_both_sidebar_letter_placeholders() -> None:
    for path, placeholder in (
        ("webapp/static/index.html", '<div class="brand-mark" aria-hidden="true">NX</div>'),
        ("webapp/static/decision-studio.html", '<span class="brand-mark">N</span>'),
    ):
        html = (ROOT / path).read_text(encoding="utf-8")
        assert placeholder not in html
        assert '<img class="brand-symbol" src="/static/seo/favicon.svg"' in html
        assert 'width="36" height="36" alt="" decoding="async"' in html
        assert 'rel="icon" type="image/svg+xml" href="/static/seo/favicon.svg"' in html
    for style in ("webapp/static/nexusena-design.css", "webapp/static/decision-studio.css"):
        css = (ROOT / style).read_text(encoding="utf-8")
        assert ".brand-mark .brand-symbol" in css
        assert "object-fit:contain" in css.replace(" ", "")


def test_served_nexusena_brand_is_local_and_both_routes_use_it() -> None:
    client = TestClient(app)
    symbol = client.get("/static/seo/favicon.svg")
    assert symbol.status_code == 200
    assert hashlib.sha256(symbol.content).hexdigest() == SHA256["webapp/static/seo/favicon.svg"]
    for route in ("/", "/studio"):
        response = client.get(route)
        assert response.status_code == 200
        assert 'src="/static/seo/favicon.svg"' in response.text
        assert 'href="/static/seo/favicon.svg"' in response.text


def test_readme_uses_approved_midnight_wordmark_and_source_is_documented() -> None:
    landing = (ROOT / "README.md").read_text(encoding="utf-8")
    docs = (ROOT / "docs/BRAND_IDENTITY.md").read_text(encoding="utf-8")
    assert 'src="docs/assets/nexusena-official-midnight.svg"' in landing
    assert "NEXUSENA_Identity_2_0" in docs
    assert "Google Drive" in docs
    assert "not an external Drive hotlink" in docs
