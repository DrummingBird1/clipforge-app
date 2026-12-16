"""The "by Solvaris" link: in the studio's settings dialog and in both READMEs, to this product's page."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PAGE = "projects/clipforge/"
SITE = "https://solvaris-website.pages.dev/"


def _read(relative):
    return (ROOT / relative).read_text(encoding="utf-8")


def test_the_settings_dialog_links_to_the_product_page():
    html = _read("src/entrypoints/web/frontend/html/40-modals.html")
    assert f'href="{SITE}{PAGE}" target="_blank" rel="noopener" dir="ltr">by Solvaris</a>' in html


def test_both_readmes_link_to_the_product_page():
    assert f"[by Solvaris]({SITE}{PAGE})" in _read("README.md")
    assert f"[by Solvaris]({SITE}he/{PAGE})" in _read("README.he.md")


def test_the_old_site_address_does_not_come_back():
    old = "solvaris-website." + "vercel.app"   # the old host answers 402
    for relative in ("README.md", "README.he.md", "mkdocs.yml"):
        assert old not in _read(relative), relative
