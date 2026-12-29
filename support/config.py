"""Settings from .env. Nothing else in the framework reads the environment."""

import os
from dataclasses import dataclass
from pathlib import Path

from dotenv import load_dotenv

ROOT_DIR = Path(__file__).resolve().parents[1]
REPORTS_DIR = ROOT_DIR / "reports"
TESTDATA_DIR = ROOT_DIR / "testdata"
BROWSERS = ("chromium", "firefox", "webkit")


@dataclass(frozen=True)
class Config:
    base_url: str
    browser: str
    headless: bool
    timeout: int
    viewport_width: int
    viewport_height: int
    retry_count: int
    test_user: str
    test_password: str
    open_report: bool


def _text(name: str, default: str = ""):
    value = os.environ.get(name, default).strip()
    if not value:
        raise RuntimeError(f"{name} is missing. Copy .env.example to .env and set {name}.")
    return value


def _number(name: str):
    value = _text(name)
    if not value.isdigit():
        raise RuntimeError(f"{name} must be a whole number, but it is '{value}'.")
    return int(value)


def _flag(name: str, default: str = ""):
    value = _text(name, default).lower()
    if value not in ("true", "false"):
        raise RuntimeError(f"{name} must be true or false, but it is '{value}'.")
    return value == "true"


def load_config():
    load_dotenv(ROOT_DIR / ".env")
    browser = _text("BROWSER").lower()
    if browser not in BROWSERS:
        raise RuntimeError(f"BROWSER must be one of {', '.join(BROWSERS)}, but it is '{browser}'.")
    return Config(
        base_url=_text("BASE_URL").rstrip("/") + "/",
        browser=browser,
        headless=_flag("HEADLESS"),
        timeout=_number("TIMEOUT"),
        viewport_width=_number("VIEWPORT_WIDTH"),
        viewport_height=_number("VIEWPORT_HEIGHT"),
        retry_count=_number("RETRY_COUNT"),
        test_user=_text("TEST_USER"),
        test_password=_text("TEST_PASSWORD"),
        open_report=_flag("OPEN_REPORT", default="false"),
    )
