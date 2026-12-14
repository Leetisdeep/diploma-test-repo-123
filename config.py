"""Project configuration loaded from environment variables."""

import os
from pathlib import Path

from dotenv import load_dotenv

BASE_DIR: Path = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")

GITHUB_UI_URL: str = os.getenv("GITHUB_UI_URL", "https://github.com")
GITHUB_API_URL: str = os.getenv("GITHUB_API_URL", "https://api.github.com")
GITHUB_TOKEN: str = os.getenv("GITHUB_TOKEN", "").strip()
BROWSER: str = os.getenv("BROWSER", "chrome")
HEADLESS: bool = os.getenv("HEADLESS", "false").lower() == "true"
EXPLICIT_WAIT: int = int(os.getenv("EXPLICIT_WAIT", "15"))
