"""Runs the features in parallel and writes the reports.

python run_tests.py                     every scenario
python run_tests.py smoke               one suite: smoke, regression or negative
python run_tests.py --tags "@TC-CRT-001"
python run_tests.py --feature cart --workers 1
python run_tests.py smoke --report      also build the Allure report and open it
"""

import argparse
import os
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from support.config import REPORTS_DIR, ROOT_DIR, load_config
from support.report import (
    failed_scenarios,
    has_scenarios,
    new_allure_results,
    open_allure_report,
    write_reports,
)
from utils.logger import get_logger

LOGGER = get_logger("run_tests")
SUITES = ("all", "smoke", "regression", "negative")


def run_feature(feature: Path, tags: list[str], allure_results: Path):
    """Run one feature in its own process. Return its result file and exit code."""
    result = REPORTS_DIR / "parts" / f"{feature.stem}.json"
    result.write_text("", encoding="utf-8")
    command = [sys.executable, "-m", "behave", str(feature.relative_to(ROOT_DIR))]
    for tag in tags:
        command += ["--tags", tag]
    command += ["--no-skipped", "-f", "json", "-o", str(result)]
    command += ["-f", "allure_behave.formatter:AllureFormatter", "-o", str(allure_results)]
    command += ["-f", "progress"]
    run = subprocess.run(
        command,
        cwd=ROOT_DIR,
        env={**os.environ, "OPEN_REPORT": "false"},  # --report opens one report for all features
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    log = REPORTS_DIR / "parts" / f"{feature.stem}.log"
    log.write_text(run.stdout + run.stderr, encoding="utf-8")
    if run.returncode:
        outcome = f"failed, see {log}"
    else:
        outcome = "passed" if has_scenarios(result) else "no matching scenarios"
    LOGGER.info("%-10s %s", feature.stem, outcome)
    return result, run.returncode


def main():
    features = {path.stem: path for path in sorted((ROOT_DIR / "features").glob("*.feature"))}
    parser = argparse.ArgumentParser(description="Run the UI tests.")
    parser.add_argument("suite", nargs="?", default="all", choices=SUITES)
    parser.add_argument("--tags", action="append", default=[], help='e.g. "@TC-CRT-001"')
    parser.add_argument("--feature", choices=features, help="run one feature only")
    parser.add_argument("--workers", type=int, default=3, help="features at a time (default 3)")
    parser.add_argument("--report", action="store_true", help="build and open the Allure report")
    args = parser.parse_args()

    load_config()  # stop now if .env is incomplete
    (REPORTS_DIR / "parts").mkdir(parents=True, exist_ok=True)
    tags = ["not @wip", *([] if args.suite == "all" else [f"@{args.suite}"]), *args.tags]
    chosen = [features[args.feature]] if args.feature else list(features.values())
    allure_results = new_allure_results()
    with ThreadPoolExecutor(max(1, args.workers)) as pool:
        results = list(pool.map(lambda feature: run_feature(feature, tags, allure_results), chosen))

    counts = write_reports([result for result, _ in results])
    report = REPORTS_DIR / "cucumber-report.json"
    for name in failed_scenarios(report):
        LOGGER.info("FAILED  %s", name)
    LOGGER.info("%d scenarios: %s", counts.total(), dict(counts))
    LOGGER.info("Report: %s", report.with_suffix(".html"))
    if not counts:
        LOGGER.info(
            "No scenario matched, or Behave could not start. See the logs in reports/parts."
        )
        return 1
    if args.report:
        open_allure_report(allure_results)
    return max(code for _, code in results)


if __name__ == "__main__":
    sys.exit(main())
