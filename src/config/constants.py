# -*- coding: utf-8 -*-
"""
Application constants and configuration values.
"""
from pathlib import Path
import yaml

# Application metadata
DEFAULT_VERSION = "0.3.3"
APP_NAME = "Hwp Helper"


def _load_version_from_settings(settings_path: Path = Path("setting.yaml")) -> str:
    """
    Read version from setting.yaml if available, otherwise use DEFAULT_VERSION.
    This lets you bump the app version in one place without changing code.
    """
    try:
        if settings_path.exists():
            with open(settings_path, encoding="utf-8") as f:
                data = yaml.safe_load(f) or {}
            return str(data.get("app_version") or DEFAULT_VERSION)
    except Exception:
        pass
    return DEFAULT_VERSION


VERSION = _load_version_from_settings()

# Directory paths
TEMPLATES_DIR = Path("templates")
IMAGES_DIR = Path("images")
TEMP_DIR = Path("temp")
ASSETS_DIR = Path("assets")

# File paths
ICON_PATH = ASSETS_DIR / "ai.ico"
AI_IMAGE_PATH = ASSETS_DIR / "ai.png"
SETTINGS_FILE = Path("setting.yaml")

# UI Configuration
DEFAULT_APP_WIDTH = 674
MIN_APP_WIDTH_RATIO = 4  # width / 4
DEFAULT_WINDOW_MARGINS = {
    "top": 20,
    "bottom": 15, 
    "left": 20,
    "right": 20,
    "header": 15,
    "footer": 5,
    "gutter": 0
}

KOICA_PAGE_MARGINS = {
    "top": 30,
    "bottom": 15,
    "left": 20, 
    "right": 15,
    "header": 0,
    "footer": 15,
    "gutter": 0
}

# Colors
DOUBLE_SPACE_HIGHLIGHT_COLOR = "#ffaa11"
DEFAULT_SHADE_COLOR = 4294967295

# Font families for processing
FONT_FAMILIES = [
    ["KoPubWorld돋움체 Bold", ("KoPubWorld돋움체 Medium", "KoPubWorld돋움체 Light")],
    ["KoPubWorld바탕체 Bold", ("KoPubWorld바탕체 Medium", "KoPubWorld바탕체 Light")],
    ["KoPub돋움체 Bold", ("KoPub돋움체 Medium", "KoPub돋움체 Light")],
    ["KoPub바탕체 Bold", ("KoPub바탕체 Medium", "KoPub바탕체 Light")],
]

# UI Layout
GRID_COLUMNS = {
    "features": 3,
    "templates": 1
}

# File patterns
HWP_FILE_PATTERN = "*.hwp"
PNG_FILE_PATTERN = "*.png"
TEMP_IMAGE_PATTERN = "001.png"
