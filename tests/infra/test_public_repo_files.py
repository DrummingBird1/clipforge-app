# tests/infra/test_public_repo_files.py
#
# 30.10.2026 (הכנה להפצה ציבורית): קובצי הקהילה של הריפו הציבורי (CONTRIBUTING, ‏SECURITY, ‏CODE_OF_CONDUCT, תבניות ה-issues
# וה-PR) קיימים ותקינים, ותמונת ה-social preview בגודל ש-GitHub מבקש - בלי רשת.
import importlib.machinery
import importlib.util
import os

import yaml
from PIL import Image

from tests import PROJECT_ROOT

ROOT_FILES = ("CONTRIBUTING.md", "SECURITY.md", "SUPPORT.md", "CODE_OF_CONDUCT.md", ".github/pull_request_template.md")
TEMPLATES = os.path.join(PROJECT_ROOT, ".github", "ISSUE_TEMPLATE")


def test_the_community_files_are_there():
    for rel in ROOT_FILES:
        assert os.path.getsize(os.path.join(PROJECT_ROOT, *rel.split("/"))) > 200, rel


def test_the_issue_forms_are_valid_and_security_goes_to_the_private_form():
    for name in ("bug_report.yml", "feature_request.yml"):
        with open(os.path.join(TEMPLATES, name), encoding="utf-8") as f:
            form = yaml.safe_load(f)
        assert form["name"] and form["description"] and form["body"], name
        ids = [item["id"] for item in form["body"] if "id" in item]
        assert len(ids) == len(set(ids)), name
    with open(os.path.join(TEMPLATES, "config.yml"), encoding="utf-8") as f:
        config = yaml.safe_load(f)
    assert config["blank_issues_enabled"] is False
    links = {link["name"]: link["url"] for link in config["contact_links"]}
    assert links["Report a security problem"].startswith("https://github.com/DrummingBird1/clipforge-app/security/")
    assert links["Questions and ideas"] == "https://github.com/DrummingBird1/clipforge-app/discussions"   # שאלות ורעיונות -> Discussions


def test_the_social_preview_is_the_size_github_asks_for():
    with Image.open(os.path.join(PROJECT_ROOT, "docs", "images", "social-preview.png")) as img:
        assert img.size == (1280, 640)
    path = os.path.join(PROJECT_ROOT, "dev", "make_social_preview.py")
    loader = importlib.machinery.SourceFileLoader("make_social_preview", path)
    module = importlib.util.module_from_spec(importlib.util.spec_from_loader("make_social_preview", loader))
    loader.exec_module(module)
    assert module.render().size == (1280, 640)   # הסקריפט עדיין מצייר בלי רשת ובלי קבצים חסרים


def test_the_roadmap_is_there_points_to_the_public_repository_and_the_readmes_link_it():
    """ROADMAP.md is organized by topic and links the public repository's Discussions and good first issues.

    The "Next" heading names a version that changes with every release, so only its prefix is checked.
    """
    import re
    with open(os.path.join(PROJECT_ROOT, "ROADMAP.md"), encoding="utf-8") as f:
        roadmap = f.read()
    assert re.search(r"^## Next\b", roadmap, re.MULTILINE), "## Next"
    for heading in ("## Studio", "## Data videos", "## Performance", "## Distribution"):
        assert heading in roadmap, heading
    github_links = re.findall(r"https://github\.com/[^\s)]+", roadmap)
    assert github_links and all(link.startswith("https://github.com/DrummingBird1/clipforge-app/") for link in github_links)
    assert "/discussions/categories/ideas" in roadmap and "good+first+issue" in roadmap
    for readme in ("README.md", "README.he.md"):
        with open(os.path.join(PROJECT_ROOT, readme), encoding="utf-8") as f:
            assert "[ROADMAP.md](ROADMAP.md)" in f.read(), readme


def test_the_readmes_install_from_the_scoop_bucket_and_releasing_updates_it():
    """30.10.2026: התקנה עם Scoop מה-bucket הציבורי DrummingBird1/scoop-clipforge, ו-Releasing כולל את עדכון ה-manifest."""
    bucket = "https://github.com/DrummingBird1/scoop-clipforge"
    for readme in ("README.md", "README.he.md"):
        with open(os.path.join(PROJECT_ROOT, readme), encoding="utf-8") as f:
            text = f.read()
        install = text[text.index("```powershell", text.index("Scoop")):]
        assert install.startswith(f"```powershell\nscoop bucket add clipforge {bucket}\nscoop install clipforge\n```"), readme
        assert "`data`" in text and "`workspace`" in text, readme
    with open(os.path.join(PROJECT_ROOT, "docs", "development.md"), encoding="utf-8") as f:
        development = f.read()
    releasing = development[development.index("### Releasing a new version"):development.index("### CI and security workflows")]
    assert f"({bucket})" in releasing and "bucket/clipforge.json" in releasing and "SHA256SUMS.txt" in releasing


def test_the_readmes_and_the_winget_page_say_the_app_was_built_with_ai_help():
    """The disclosure is visible on every page that offers the download (the release notes: test_release_workflow.py)."""
    path = os.path.join(PROJECT_ROOT, "dev", "make_winget_manifest.py")
    loader = importlib.machinery.SourceFileLoader("make_winget_manifest", path)
    module = importlib.util.module_from_spec(importlib.util.spec_from_loader("make_winget_manifest", loader))
    loader.exec_module(module)
    locale = module.manifests("9.9.9", "ab" * 32)["DrummingBird1.ClipForge.locale.en-US.yaml"]
    assert yaml.safe_load(locale)["Description"] == "ClipForge was built with the help of AI tools and tested by the developer."
    for readme, line in (("README.md", "built with the help of AI tools and tested by the developer"),
                         ("README.he.md", "נבנתה בעזרת כלי AI ונבדקה בידי המפתח")):
        with open(os.path.join(PROJECT_ROOT, readme), encoding="utf-8") as f:
            assert line in f.read(), readme


def test_the_code_signing_policy_is_linked_from_the_readmes_and_the_site():
    """The page SignPath Foundation asks for: linked under that name from the home page and the docs site."""
    with open(os.path.join(PROJECT_ROOT, "docs", "code_signing_policy.md"), encoding="utf-8") as f:
        policy = f.read()
    for heading in ("# Code signing policy", "## What gets signed", "## Team and roles", "## Privacy"):
        assert heading in policy, heading
    for page in ("README.md", "README.he.md"):
        with open(os.path.join(PROJECT_ROOT, page), encoding="utf-8") as f:
            text = f.read()
        assert "## Code signing policy" in text and "(docs/code_signing_policy.md)" in text, page
    with open(os.path.join(PROJECT_ROOT, "mkdocs.yml"), encoding="utf-8") as f:
        assert "code_signing_policy.md" in f.read()
