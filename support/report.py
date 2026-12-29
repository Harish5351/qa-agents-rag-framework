"""Merges the results of all workers into one JSON and one HTML report."""

import json
import shutil
import subprocess
import webbrowser
from base64 import b64decode
from collections import Counter
from datetime import datetime
from html import escape
from pathlib import Path
from typing import TypedDict

from support.config import REPORTS_DIR
from utils.logger import get_logger

LOGGER = get_logger(__name__)
ALLURE_VERSION = "3.34.1"


class Embedding(TypedDict):
    mime_type: str
    data: str


class Result(TypedDict, total=False):
    status: str
    duration: float
    error_message: list[str] | str


class Step(TypedDict, total=False):
    keyword: str
    name: str
    result: Result
    embeddings: list[Embedding]


class Element(TypedDict, total=False):
    type: str
    name: str
    location: str
    status: str
    tags: list[str]
    steps: list[Step]


class Feature(TypedDict, total=False):
    name: str
    elements: list[Element]


STYLE = """
body{font:15px/1.5 system-ui,sans-serif;margin:2rem auto;max-width:1000px;padding:0 1rem;color:#1f2933}
details{border:1px solid #d5dbe1;border-left-width:6px;border-radius:4px;margin:.4rem 0;padding:.4rem .8rem}
.passed{border-left-color:#2e7d32}.failed,.error{border-left-color:#c62828}
summary{cursor:pointer}small{color:#52606d}pre{background:#f5f7fa;padding:.6rem;overflow-x:auto}
img{max-width:100%;border:1px solid #d5dbe1}li.failed,li.error{color:#c62828}
"""


def write_reports(parts: list[Path]):
    """Write both reports. Return the number of scenarios per status."""
    features: list[Feature] = []
    for part in parts:
        features += _read(part)
    for feature in features:
        feature["elements"] = _last_attempts(feature.get("elements", []))
    features = [feature for feature in features if feature["elements"]]
    counts = Counter(e["status"] for feature in features for e in feature["elements"])
    report = REPORTS_DIR / "cucumber-report.json"
    report.write_text(json.dumps(features, indent=2), encoding="utf-8")
    report.with_suffix(".html").write_text(_page(features, counts), encoding="utf-8")
    return counts


def new_allure_results():
    """Return a new folder for the Allure results of one run."""
    return REPORTS_DIR / "allure-results" / datetime.now().strftime("%Y%m%d-%H%M%S")


def open_allure_report(results: Path):
    """Build the Allure report and open it. A problem here never fails the tests."""
    try:
        page = build_allure_report(results)
    except RuntimeError as error:
        LOGGER.error("%s", error)
        return
    LOGGER.info("Allure report: %s", page)
    if not webbrowser.open(page.as_uri()):
        LOGGER.warning("The browser could not be opened. Open the report yourself.")


def build_allure_report(results: Path):
    """Build one HTML file from the Allure results of a run. Return its path."""
    npx = shutil.which("npx")
    if not npx:
        raise RuntimeError("No Allure report: npx was not found. Install Node.js 22.18 or later.")
    folder = REPORTS_DIR / "allure-report"
    command = [npx, "--yes", f"allure@{ALLURE_VERSION}", "awesome", str(results)]
    command += ["--single-file", "-o", str(folder)]
    run = subprocess.run(command, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if run.returncode:
        raise RuntimeError(f"No Allure report from {results}: {run.stdout}{run.stderr}")
    return folder / "index.html"


def has_scenarios(part: Path):
    return any(_last_attempts(f.get("elements", [])) for f in _read(part))


def failed_scenarios(report: Path):
    return [
        f"{e['name']} ({e['location']})"
        for feature in _read(report)
        for e in feature["elements"]
        if e["status"] != "passed"
    ]


def _read(path: Path):
    """Read a result file. It is empty if Behave ran nothing or could not start."""
    text = path.read_text(encoding="utf-8").strip()
    return json.loads(text) if text else []


def _last_attempts(elements: list[Element]):
    """Keep scenarios that ran. A retried scenario counts once, by its last attempt."""
    latest = {
        element["location"]: element
        for element in elements
        if element.get("type") == "scenario"
        and element.get("status") not in ("skipped", "untested")
    }
    return list(latest.values())


def _page(features: list[Feature], counts: Counter[str]):
    totals = ", ".join(f"{number} {status}" for status, number in sorted(counts.items()))
    body = "".join(
        f"<h2>{escape(feature['name'])}</h2>" + "".join(map(_scenario, feature["elements"]))
        for feature in features
    )
    return (
        "<!DOCTYPE html><html lang='en'><head><meta charset='utf-8'><title>Test report</title>"
        f"<style>{STYLE}</style></head><body><h1>Test report</h1>"
        f"<p>{counts.total()} scenarios: {totals}</p>{body}</body></html>"
    )


def _scenario(element: Element):
    status = element["status"]
    steps = "".join(map(_step, element.get("steps", [])))
    return (
        f"<details class='{escape(status)}'{'' if status == 'passed' else ' open'}>"
        f"<summary>{escape(element['name'])} <small>{escape(status)} "
        f"{escape(' '.join(element.get('tags', [])))}</small></summary><ul>{steps}</ul></details>"
    )


def _step(step: Step):
    result = step.get("result", {})
    status = result.get("status", "not run")
    error = result.get("error_message", "")
    text = error if isinstance(error, str) else "\n".join(error)
    return (
        f"<li class='{escape(status)}'>{escape(step['keyword'])} {escape(step['name'])} "
        f"<small>{escape(status)} {result.get('duration', 0):.1f}s</small>"
        + (f"<pre>{escape(text)}</pre>" if text else "")
        + "".join(map(_embedding, step.get("embeddings", [])))
        + "</li>"
    )


def _embedding(item: Embedding):
    if item["mime_type"].startswith("image/"):
        source = f"data:{escape(item['mime_type'])};base64,{escape(item['data'])}"
        return f"<img alt='Screenshot of the failure' src='{source}'>"
    return f"<pre>{escape(b64decode(item['data']).decode())}</pre>"
