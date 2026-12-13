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
        "giwaxs-agent": "Wheel",
        "battery-fast-charge-modeling": "Wheel",
        "gpu-queue": "Mac DMG",
        "info-radar": "ZIP",
        "session-reader": "Wheel",
        "sjtu-canvas-review": "Wheel + ZIP",
        "sjtu-calendar-sync": "ZIP",
        "ees-stay-monitor-skill": "ZIP",
        "qrwatch": "Wheel",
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


def test_course_preview_and_offline_demo_share_one_version_and_checksum_list():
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
    assert re.findall(
        r"\(https://ferryyer\.github\.io/demos/([^/]+)/v(\d+\.\d+\.\d+)/\)", intro
    ) == [("sjtu-canvas-review", version)]
    assert "Chinese" in intro and "在线试学" in intro
    assert "answer key" in intro and "附自测答案" in intro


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


def test_offline_examples_stay_with_their_project_and_preview_options():
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    intro = readme.partition("| [**")[0]
    assert "Check file" in intro and "核验文件" in intro
    _, opening, section = intro.partition("<details>")
    examples, closing, _ = section.partition("</details>")
    assert opening and closing and "<summary>" in examples
    expected = {
        "battery-fast-charge-modeling": "battery-model --demo --check-input",
        "info-radar": "python3 radar.py --import-opml examples/subscriptions.opml",
        "sjtu-calendar-sync": "python3 scripts/sjtu_calendar_sync.py --demo",
        "ees-stay-monitor-skill": "python3 -I -B scripts/check_window.py --demo",
        "qrwatch": "python -m qrwatch --demo",
    }
    entries = re.findall(
        r"^- \[([^]]+)\]\(https://github\.com/Ferryyer/([^/)]+)\).*?`([^`]+)`$",
        examples,
        re.MULTILINE,
    )
    assert len(entries) == len(expected)
    assert {(label, repo, command) for label, repo, command in entries} == {
        (repo, repo, command) for repo, command in expected.items()
    }
    assert re.findall(r"`([^`]+)`", examples) == [entry[2] for entry in entries]


def test_runtime_limits_are_visible_next_to_downloads():
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    rows = {r.split("**")[1]: r for r in readme.splitlines() if r.startswith("| [**")}
    assert "Python 3.11–3.13" in rows["giwaxs-agent"]
    assert "Python 3.10+" in rows["battery-fast-charge-modeling"]
    assert "Python 3.10+" in rows["info-radar"]
    assert "Python 3.11+" in rows["qrwatch"] and "Windows" in rows["qrwatch"]
    assert "Python 3.11+" in rows["sjtu-calendar-sync"]
    assert "Python 3.9+" in rows["ees-stay-monitor-skill"]
    assert "Zstd · Python 3.14+" in rows["session-reader"]
