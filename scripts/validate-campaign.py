#!/usr/bin/env python3
"""Validate the Masar campaign package without third-party dependencies."""
from __future__ import annotations
import csv
import json
import shutil
import subprocess
import tempfile
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
errors: list[str] = []

def require(path: str) -> Path:
    p = ROOT / path
    if not p.is_file():
        errors.append(f"Missing required file: {path}")
    return p

class PageParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.ids: list[str] = []
        self.scripts: list[str] = []
        self.in_script = False
        self.current_script: list[str] = []
    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "id" in attrs:
            self.ids.append(attrs["id"])
        if tag == "script":
            self.in_script = True
            self.current_script = []
    def handle_endtag(self, tag):
        if tag == "script" and self.in_script:
            self.scripts.append("".join(self.current_script))
            self.in_script = False
    def handle_data(self, data):
        if self.in_script:
            self.current_script.append(data)

manifest_path = require("campaign-ready/campaign-manifest.json")
csv_path = require("campaign-ready/content-plan.csv")
html_path = require("campaign/index.html")
require("campaign-ready/launch-campaign.md")
require("campaign-ready/official-logo-white.png")
for image in ("road", "gateway", "globe"):
    require(f"backgrounds/teaser-{image}.png")

if manifest_path.exists():
    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        if manifest.get("campaign_id") != "masar-launch-2026":
            errors.append("Unexpected campaign_id in manifest")
        if len(manifest.get("assets", [])) != 7:
            errors.append("Manifest must contain seven campaign assets (six teasers plus reveal)")
        if manifest.get("status") != "needs-approval":
            errors.append("Manifest must remain needs-approval until owner sign-off")
        for item in manifest.get("assets", []):
            for key in ("id", "format", "headline", "status"):
                if not item.get(key):
                    errors.append(f"Manifest asset missing {key}: {item.get('id', '<unknown>')}")
        backgrounds = manifest.get("background_assets", [])
        if len(backgrounds) != 3 or any(item.get("status") != "approved" for item in backgrounds):
            errors.append("Manifest must record all three approved campaign backgrounds")
        poster_exports = manifest.get("poster_exports", [])
        if len(poster_exports) != 18:
            errors.append("Manifest must list all eighteen poster format exports")
        if not manifest.get("png_export", {}).get("available"):
            errors.append("Manifest must describe browser PNG export availability")
        for item in backgrounds + poster_exports:
            file_path = item.get("file")
            if file_path and not (ROOT / file_path).is_file():
                errors.append(f"Manifest references missing file: {file_path}")
    except Exception as exc:
        errors.append(f"Invalid campaign manifest JSON: {exc}")

if csv_path.exists():
    try:
        with csv_path.open(encoding="utf-8-sig", newline="") as stream:
            rows = list(csv.reader(stream))
        if len(rows) != 7:
            errors.append(f"Content CSV expected header + 6 teaser posts; found {len(rows)} rows")
        if rows and len(rows[0]) < 8:
            errors.append("Content CSV is missing expected columns")
    except Exception as exc:
        errors.append(f"Invalid content plan CSV: {exc}")

for page_path in ("campaign/index.html", "campaign/posters/index.html", "studio/index.html"):
    page_file = require(page_path)
    if not page_file.exists():
        continue
    parser = PageParser()
    try:
        parser.feed(page_file.read_text(encoding="utf-8"))
        duplicates = sorted({x for x in parser.ids if parser.ids.count(x) > 1})
        if duplicates:
            errors.append(f"Duplicate HTML ids in {page_path}: " + ", ".join(duplicates))
        if page_path == "campaign/index.html":
            required_ids = {"planList", "deliveryChecklist", "exportJson", "exportPlan", "exportPlanDelivery"}
            missing = sorted(required_ids - set(parser.ids))
            if missing:
                errors.append("Campaign workspace missing controls: " + ", ".join(missing))
        if page_path == "campaign/posters/index.html":
            gallery_html = page_file.read_text(encoding="utf-8")
            if gallery_html.count("data-svg=") != 18:
                errors.append("Poster gallery must expose eighteen PNG export controls")
        if shutil.which("node"):
            with tempfile.NamedTemporaryFile("w", suffix=".js", encoding="utf-8", delete=False) as tmp:
                tmp.write("\n".join(parser.scripts))
                js_path = tmp.name
            result = subprocess.run(["node", "--check", js_path], capture_output=True, text=True)
            Path(js_path).unlink(missing_ok=True)
            if result.returncode:
                errors.append(f"JavaScript syntax error in {page_path}: " + (result.stderr.strip() or result.stdout.strip()))
    except Exception as exc:
        errors.append(f"Could not parse {page_path}: {exc}")

poster_files = [
    "01-road.svg", "02-gateway.svg", "03-globe.svg",
    "road-square.svg", "gateway-square.svg", "globe-square.svg",
    "road-story.svg", "gateway-story.svg", "globe-story.svg",
    "04-phone.svg", "05-discover.svg", "06-route.svg",
    "04-phone-square.svg", "05-discover-square.svg", "06-route-square.svg",
    "04-phone-story.svg", "05-discover-story.svg", "06-route-story.svg",
]
for name in poster_files:
    rel = f"campaign/posters/{name}"
    p = require(rel)
    if not p.exists():
        continue
    try:
        root = ET.parse(p).getroot()
        for element in root.iter():
            for attr, value in element.attrib.items():
                if attr.split("}")[-1] != "href":
                    continue
                parsed = urlparse(value)
                if parsed.scheme or value.startswith("data:") or value.startswith("#"):
                    continue
                target = (p.parent / parsed.path).resolve()
                if not target.is_file():
                    errors.append(f"Broken SVG asset reference in {rel}: {value}")
    except Exception as exc:
        errors.append(f"Invalid SVG {rel}: {exc}")

if errors:
    print("Masar campaign validation FAILED:")
    for error in errors:
        print(" - " + error)
    raise SystemExit(1)
print("Masar campaign validation passed: manifest, CSV, workspace, 3 backgrounds, logo and 18 SVG poster exports across six campaign concepts.")
