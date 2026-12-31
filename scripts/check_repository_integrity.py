#!/usr/bin/env python3
"""Check structural integrity of the Data & AI Visual Handbook repository.

This validator checks repository metadata, local page links, selected artwork
references, and basic PNG technical properties. It deliberately does not
judge illustration quality, teaching accuracy, OCR, or author approval.
"""
from __future__ import annotations

import re
import struct
import sys
from pathlib import Path, PurePosixPath
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
TOPICS = ROOT / "topics"
PAGES = ROOT / "pages"
ASSETS = ROOT / "assets"
ASSET_REGISTER = ASSETS / "README.md"
EXPECTED_TOPIC_COUNT = 132
MIN_PNG_WIDTH = 1280
MIN_PNG_HEIGHT = 720
ASSET_NAME = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*-v\d{2}\.png$")
TOPIC_FILE = re.compile(r"^DNAI-(\d{3})-[a-z0-9]+(?:-[a-z0-9]+)*\.md$")
PAGE_FILE = re.compile(r"^(\d{3})_[a-z0-9]+(?:-[a-z0-9]+)*\.md$")
LINK = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
IMAGE = re.compile(r"!\[[^\]]*\]\(([^)]+)\)")
FRONTMATTER = re.compile(r"\A---\s*\n(.*?)\n---\s*(?:\n|\Z)", re.S)
HEADING = re.compile(r"^#\s+DNAI-(\d{3})\s+[—-]\s+(.+?)\s*$", re.M)


class Audit:
    def __init__(self) -> None:
        self.errors: list[str] = []
        self.warnings: list[str] = []
        self.checks = 0

    def ok(self) -> None:
        self.checks += 1

    def fail(self, message: str) -> None:
        self.errors.append(message)

    def warn(self, message: str) -> None:
        self.warnings.append(message)


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def frontmatter(text: str, path: Path) -> dict[str, str]:
    match = FRONTMATTER.match(text)
    if not match:
        audit.fail(f"{rel(path)}: missing or malformed YAML frontmatter")
        return {}
    values: dict[str, str] = {}
    for line in match.group(1).splitlines():
        if not line.strip() or line.lstrip().startswith("#") or ":" not in line:
            continue
        key, value = line.split(":", 1)
        values[key.strip()] = value.strip().strip('"').strip("'")
    return values


def rel(path: Path) -> str:
    return path.relative_to(ROOT).as_posix()


def resolve_local(source: Path, raw_target: str) -> Path | None:
    target = raw_target.strip().split()[0].strip("<>")
    parsed = urlsplit(target)
    if parsed.scheme or parsed.netloc or target.startswith("mailto:"):
        return None
    path_text = unquote(parsed.path)
    if not path_text:
        return source
    if path_text.startswith("/"):
        candidate = ROOT / path_text.lstrip("/")
    else:
        candidate = source.parent / PurePosixPath(path_text)
    return candidate.resolve()


def png_dimensions(path: Path) -> tuple[int, int] | None:
    try:
        with path.open("rb") as stream:
            header = stream.read(24)
        if len(header) < 24 or header[:8] != b"\x89PNG\r\n\x1a\n" or header[12:16] != b"IHDR":
            return None
        return struct.unpack(">II", header[16:24])
    except OSError:
        return None


def selected_register() -> dict[str, str]:
    text = read_text(ASSET_REGISTER)
    section = text.split("## Selected artwork used by published reader pages", 1)
    if len(section) != 2:
        audit.fail("assets/README.md: selected-artwork register heading is missing")
        return {}
    section = section[1].split("\n## ", 1)[0]
    selected: dict[str, str] = {}
    row_re = re.compile(r"^\|\s*(DNAI-\d{3})\s+—[^|]*\|\s*\[([^\]]+)\]\(([^)]+)\)\s*\|", re.M)
    for match in row_re.finditer(section):
        topic_id, _label, target = match.groups()
        selected[topic_id] = target.strip()
    if not selected:
        audit.fail("assets/README.md: no selected artwork rows could be parsed")
    return selected


audit = Audit()


def main() -> int:
    if not TOPICS.is_dir() or not PAGES.is_dir() or not ASSETS.is_dir():
        print("ERROR: run this script from a complete repository checkout.")
        return 2

    # 1. Topic blueprint inventory and identity.
    topic_files = sorted(TOPICS.glob("*.md"))
    topic_by_id: dict[str, Path] = {}
    for path in topic_files:
        match = TOPIC_FILE.match(path.name)
        if not match:
            audit.fail(f"{rel(path)}: topic filename must use DNAI-NNN-slug.md")
            continue
        topic_id = f"DNAI-{match.group(1)}"
        if topic_id in topic_by_id:
            audit.fail(f"{topic_id}: duplicate topic blueprint")
        topic_by_id[topic_id] = path
        text = read_text(path)
        heading = HEADING.search(text)
        if not heading:
            audit.fail(f"{rel(path)}: first-level heading must identify {topic_id} and title")
        elif heading.group(1) != match.group(1):
            audit.fail(f"{rel(path)}: filename ID and heading ID disagree")
        audit.ok()

    expected_ids = {f"DNAI-{n:03d}" for n in range(1, EXPECTED_TOPIC_COUNT + 1)}
    actual_ids = set(topic_by_id)
    for missing in sorted(expected_ids - actual_ids):
        audit.fail(f"{missing}: topic blueprint is missing")
    for unexpected in sorted(actual_ids - expected_ids):
        audit.fail(f"{unexpected}: topic ID falls outside the expected 001–{EXPECTED_TOPIC_COUNT:03d} range")
    if len(topic_files) != EXPECTED_TOPIC_COUNT:
        audit.fail(f"Expected {EXPECTED_TOPIC_COUNT} topic Markdown files; found {len(topic_files)}")
    else:
        audit.ok()

    # 2. Selected-artwork register.
    selected = selected_register()

    # 3. Reader-page metadata, image references, links and navigation.
    page_files = sorted(PAGES.glob("*.md"))
    page_records: list[dict[str, object]] = []
    page_ids: set[str] = set()
    for path in page_files:
        match = PAGE_FILE.match(path.name)
        if not match:
            audit.fail(f"{rel(path)}: reader-page filename must use NNN_slug.md")
            continue
        text = read_text(path)
        meta = frontmatter(text, path)
        topic_id = meta.get("topic_id", "")
        if not re.fullmatch(r"DNAI-\d{3}", topic_id):
            audit.fail(f"{rel(path)}: missing or invalid topic_id")
        elif topic_id in page_ids:
            audit.fail(f"{rel(path)}: duplicate reader page for {topic_id}")
        else:
            page_ids.add(topic_id)

        required = ("title", "page_status", "visual_status", "blueprint")
        for key in required:
            if not meta.get(key):
                audit.fail(f"{rel(path)}: required frontmatter field '{key}' is missing")

        blueprint_value = meta.get("blueprint", "")
        blueprint_path = resolve_local(path, blueprint_value) if blueprint_value else None
        if not blueprint_path or not blueprint_path.is_file():
            audit.fail(f"{rel(path)}: blueprint path does not resolve: {blueprint_value!r}")
            blueprint_text = ""
        else:
            blueprint_text = read_text(blueprint_path)
            heading = HEADING.search(blueprint_text)
            if topic_id and (not heading or f"DNAI-{heading.group(1)}" != topic_id):
                audit.fail(f"{rel(path)}: blueprint identity does not match {topic_id}")
            elif heading and meta.get("title") and heading.group(2).strip() != meta["title"].strip():
                audit.fail(f"{rel(path)}: blueprint title and reader-page title disagree")
            if blueprint_path.parent != TOPICS:
                audit.fail(f"{rel(path)}: blueprint must resolve inside topics/")
            audit.ok()

        page_heading = re.search(r"^#\s+(.+?)\s*$", text, re.M)
        if page_heading and meta.get("title") and page_heading.group(1).strip() != meta["title"].strip():
            audit.fail(f"{rel(path)}: frontmatter title and reader-page H1 disagree")
        elif page_heading:
            audit.ok()

        if topic_id and topic_id not in topic_by_id:
            audit.fail(f"{rel(path)}: {topic_id} has no matching topic blueprint")

        status = meta.get("page_status", "")
        image_value = meta.get("image", "")
        embedded = IMAGE.findall(text)
        if status == "published":
            if meta.get("visual_status") != "author-approved":
                audit.fail(f"{rel(path)}: published page must have visual_status: author-approved")
            if not image_value:
                audit.fail(f"{rel(path)}: published page has no frontmatter image")
            image_path = resolve_local(path, image_value) if image_value else None
            if not image_path or not image_path.is_file():
                audit.fail(f"{rel(path)}: selected image path does not resolve: {image_value!r}")
            else:
                if image_path.parent != ASSETS:
                    audit.fail(f"{rel(path)}: selected image must be directly inside assets/, not archive/candidate storage")
                if not ASSET_NAME.fullmatch(image_path.name):
                    audit.fail(f"{rel(path)}: selected image filename is not canonical: {image_path.name}")
                if image_path.name.lower().startswith("dnai-") or "candidate" in image_path.name.lower() or "evaluation" in image_path.name.lower():
                    audit.fail(f"{rel(path)}: selected image uses a prohibited identifier/candidate filename")
                dimensions = png_dimensions(image_path)
                if dimensions is None:
                    audit.fail(f"{rel(path)}: selected image is not a readable PNG")
                else:
                    width, height = dimensions
                    if width < MIN_PNG_WIDTH or height < MIN_PNG_HEIGHT:
                        audit.fail(f"{rel(path)}: selected PNG is below {MIN_PNG_WIDTH}×{MIN_PNG_HEIGHT}: {width}×{height}")
                    if abs((width / height) - (16 / 9)) > 0.01:
                        audit.fail(f"{rel(path)}: selected PNG is not approximately 16:9: {width}×{height}")
                    audit.ok()
                if len(embedded) != 1:
                    audit.fail(f"{rel(path)}: published page must embed exactly one visual note; found {len(embedded)}")
                elif resolve_local(path, embedded[0]) != image_path:
                    audit.fail(f"{rel(path)}: embedded image and frontmatter image do not match")
                else:
                    audit.ok()
            if image_path and blueprint_text and image_path.name not in blueprint_text:
                audit.fail(f"{rel(path)}: selected image is not referenced in its topic blueprint")
            register_image = selected.get(topic_id, "")
            expected_register_path = (ASSETS / register_image).resolve() if register_image else None
            if not register_image:
                audit.fail(f"{rel(path)}: {topic_id} is absent from selected-artwork register")
            elif image_path and expected_register_path != image_path:
                audit.fail(f"{rel(path)}: page image and selected-artwork register disagree ({image_path.name} vs {register_image})")
            else:
                audit.ok()
        elif status in {"editorial-placeholder", "blocked"}:
            if image_value or embedded:
                audit.fail(f"{rel(path)}: {status} page must not select or embed artwork")
            if status == "blocked" and meta.get("visual_status") not in {"asset-mismatch", "blocked", "pending"}:
                audit.warn(f"{rel(path)}: blocked page has unusual visual_status '{meta.get('visual_status')}'")
            audit.ok()
        else:
            audit.fail(f"{rel(path)}: unsupported page_status '{status}'")

        # Check all local links and embedded images in reader pages.
        for target in LINK.findall(text):
            resolved = resolve_local(path, target)
            if resolved is not None and not resolved.exists():
                audit.fail(f"{rel(path)}: broken local link or image target: {target}")
            else:
                audit.ok()
        page_records.append({
            "path": path,
            "text": text,
            "meta": meta,
            "status": status,
            "number": int(match.group(1)),
            "topic_id": topic_id,
        })

    # A page register entry must not silently refer to a non-published page.
    published_ids = {str(p["topic_id"]) for p in page_records if p["status"] == "published"}
    for topic_id, filename in selected.items():
        target = (ASSETS / filename).resolve()
        if topic_id not in published_ids:
            audit.fail(f"assets/README.md: selected-artwork row {topic_id} has no published reader page")
        if target.parent != ASSETS or not target.is_file():
            audit.fail(f"assets/README.md: selected-artwork row {topic_id} points to missing/non-active asset {filename}")

    # Published-page navigation follows the available reader sequence. Part 1
    # deliberately includes book-pages interstitials around the concept pages:
    # series map -> Part 1 map -> DNAI-001..012 -> recap -> Part 2 preview -> DNAI-013.
    published = sorted(
        [p for p in page_records if p["status"] == "published"],
        key=lambda p: int(p["number"]),
    )
    part1_navigation = {
        "DNAI-001": ("002-part-1-coverage-map.md", "002_observation-and-measurement.md"),
        "DNAI-002": ("001_reality-events-and-observations.md", "003_entities-attributes-and-relationships.md"),
        "DNAI-003": ("002_observation-and-measurement.md", "004_data.md"),
        "DNAI-004": ("003_entities-attributes-and-relationships.md", "005_information.md"),
        "DNAI-005": ("004_data.md", "006_context-and-meaning.md"),
        "DNAI-006": ("005_information.md", "007_knowledge.md"),
        "DNAI-007": ("006_context-and-meaning.md", "008_data-types-values-and-units.md"),
        "DNAI-008": ("007_knowledge.md", "009_representation-formats-and-encoding.md"),
        "DNAI-009": ("008_data-types-values-and-units.md", "010_structured-semi-structured-and-unstructured-data.md"),
        "DNAI-010": ("009_representation-formats-and-encoding.md", "011_metadata.md"),
        "DNAI-011": ("010_structured-semi-structured-and-unstructured-data.md", "012_schemas-semantics-and-vocabularies.md"),
        "DNAI-012": ("011_metadata.md", "015-part-1-recap.md"),
        "DNAI-013": ("016-part-2-preview.md", "014_computer-hardware.md"),
    }
    for index, record in enumerate(published):
        path = record["path"]
        text = str(record["text"])
        local_targets = {
            PurePosixPath(urlsplit(target.strip().split()[0].strip("<>")).path).name
            for target in LINK.findall(text)
            if urlsplit(target.strip().split()[0].strip("<>")).path.endswith(".md")
        }
        if "KNOWLEDGE_ARCHITECTURE.md" not in local_targets:
            audit.fail(f"{rel(path)}: published page has no Table of Contents link")
        else:
            audit.ok()

        topic_id = str(record["topic_id"])
        if topic_id in part1_navigation:
            expected_previous, expected_next = part1_navigation[topic_id]
        else:
            expected_previous = published[index - 1]["path"].name if index > 0 else None
            expected_next = published[index + 1]["path"].name if index < len(published) - 1 else None

        if expected_previous:
            if expected_previous not in local_targets:
                audit.fail(f"{rel(path)}: previous-page navigation must target {expected_previous}")
            else:
                audit.ok()
        if expected_next:
            if expected_next not in local_targets:
                audit.fail(f"{rel(path)}: next-page navigation must target {expected_next}")
            else:
                audit.ok()

    # 4. Active asset directory naming hygiene. Archive is intentionally exempt.
    active_pngs = sorted(ASSETS.glob("*.png"))
    for path in active_pngs:
        if not ASSET_NAME.fullmatch(path.name):
            audit.fail(f"{rel(path)}: active asset filename must be lowercase <slug>-vNN.png")
        if path.name.lower().startswith("dnai-") or "candidate" in path.name.lower() or "evaluation" in path.name.lower():
            audit.fail(f"{rel(path)}: active assets/ must not contain ID-prefixed or candidate/evaluation files")
        audit.ok()

    # 5. Report.
    print("Repository integrity check")
    print(f"- Topic blueprints: {len(topic_files)} (expected {EXPECTED_TOPIC_COUNT})")
    print(f"- Reader pages: {len(page_records)}")
    print(f"- Published pages: {len(published)}")
    print(f"- Selected artwork register entries: {len(selected)}")
    print(f"- Active PNG assets: {len(active_pngs)}")
    print(f"- Structural checks passed: {audit.checks}")
    print(f"- Warnings: {len(audit.warnings)}")
    print(f"- Errors: {len(audit.errors)}")
    for warning in audit.warnings:
        print(f"WARNING: {warning}")
    for error in audit.errors:
        print(f"ERROR: {error}")
    if audit.errors:
        print("RESULT: FAIL")
        return 1
    print("RESULT: PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
