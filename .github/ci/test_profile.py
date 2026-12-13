"""Check the profile and compatibility downloads without executing the widget."""

import hashlib
import json
import re
import xml.etree.ElementTree as ET
from pathlib import Path
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[2]
DOWNLOADS = ROOT / "downloads"
RAW = "https://raw.githubusercontent.com/Ferryyer/Ferryyer/main/"


def test_profile_artwork():
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    paths = re.findall(
        r'(?:src|srcset)="' + re.escape(RAW) + r'(assets/[^"]+)"', readme
    )
    assert paths
    for path in set(paths):
        image = ROOT / path
        assert image.is_file() and image.stat().st_size > 0
        if image.suffix == ".svg":
            assert ET.parse(image).getroot().tag == "{http://www.w3.org/2000/svg}svg"


def test_project_labels_match_unique_repository_links():
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    rows = [line for line in readme.splitlines() if line.startswith("| [**")]
    assert rows
    names = set()
    for row in rows:
        link = re.match(
            r"\| \[\*\*([^*]+)\*\*\]\(https://github.com/Ferryyer/([^/)]+)\)", row
        )
        assert link, "Expected a project link in the first column"
        label, repo = link.groups()
        assert label == repo
        assert repo.casefold() not in names
        names.add(repo.casefold())


def test_widget_update_matches_downloads():
    metadata = json.loads(
        (ROOT / "updates/gpu-queue-widget.json").read_text(encoding="utf-8")
    )
    assert metadata["schema"] == 1
    version = metadata["version"]
    assert re.fullmatch(r"\d+\.\d+\.\d+", version)
    filename = f"GPU-Queue-Widget-{version}-macOS.zip"
    alias = "GPU-Queue-Widget-macOS.zip"
    assert metadata["url"] == RAW + "downloads/" + filename

    hashes = {}
    for line in (DOWNLOADS / "SHA256SUMS").read_text(encoding="utf-8").splitlines():
        checksum, name = line.split(maxsplit=1)
        assert name == Path(name).name and name not in hashes
        assert re.fullmatch(r"[0-9a-f]{64}", checksum)
        assert hashlib.sha256((DOWNLOADS / name).read_bytes()).hexdigest() == checksum
        hashes[name] = checksum

    assert hashes[filename] == hashes[alias] == metadata["sha256"]
    archive = DOWNLOADS / filename
    assert archive.stat().st_size == metadata["bytes"]
    with ZipFile(archive) as bundle:
        versions = [n for n in bundle.namelist() if Path(n).name == "VERSION"]
        assert len(versions) == 1
        assert bundle.read(versions[0]).decode().strip() == version


def test_project_downloads_link_to_their_own_latest_releases():
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    rows = [line for line in readme.splitlines() if line.startswith("| [**")]
    assert "https://ferryyer.github.io/#index" in readme
    expected = {
        "battery-fast-charge-modeling": "Wheel",
        "gpu-queue": "Mac DMG",
        "info-radar": "ZIP",
        "session-reader": "Wheel",
        "sjtu-canvas-review": "Wheel + ZIP",
    }
    for name, label in expected.items():
        (row,) = [line for line in rows if line.startswith(f"| [**{name}**]")]
        assert f"[{label} ↗](https://github.com/Ferryyer/{name}/releases/latest)" in row
    targets = re.findall(
        r"https://github\.com/Ferryyer/([^/]+)/releases/([^)]+)\)", "\n".join(rows)
    )
    assert sorted(targets) == sorted((repo, "latest") for repo in expected)
    assert "gpu-queue/blob/main/docs/widget-update-1.1.4.md" in readme


def test_canvas_project_links_both_skills():
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    (row,) = [
        line
        for line in readme.splitlines()
        if line.startswith("| [**sjtu-canvas-review**]")
    ]
    source = "https://github.com/Ferryyer/sjtu-canvas-review/tree/main/skills/"
    assert re.findall(re.escape(source) + r"([a-z-]+)\)", row) == [
        "sjtu-canvas-review",
        "sjtu-canvas-review-html",
    ]


def test_both_catalog_views_have_chinese_and_english_links():
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    intro = readme.split("| [**", 1)[0]
    routes = re.findall(r"\(https://ferryyer\.github\.io/#([^)]+)\)", intro)
    assert sorted(routes) == ["downloads", "downloads/en", "index", "index/en"]


def test_offline_demo_matches_its_version_and_checksum_list():
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    intro = readme.split("| [**", 1)[0]
    assets = re.findall(
        r"\(https://github\.com/Ferryyer/sjtu-canvas-review/releases/download/"
        r"v(\d+\.\d+\.\d+)/([^/)]+)\)",
        intro,
    )
    assert len(assets) == 2
    version = assets[0][0]
    assert set(assets) == {
        (version, f"review-demo-{version}.zip"),
        (version, "SHA256SUMS"),
    }
    assert f"[Demo ZIP · v{version}]" in intro
    assert "review-demo/index.html" in intro


def test_noncommercial_labels_link_to_the_correct_project_terms():
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    assert "PolyForm Noncommercial 1.0.0" in readme
    labelled = set()
    for row in readme.splitlines():
        if not row.startswith("| [**") or "[NC]" not in row:
            continue
        repo = row.split("**")[1]
        assert f"[NC](https://github.com/Ferryyer/{repo}/blob/main/LICENSE)" in row
        labelled.add(repo)
    assert labelled == {
        "battery-fast-charge-modeling",
        "giwaxs-agent",
        "info-radar",
        "sjtu-calendar-sync",
    }
