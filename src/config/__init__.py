# -*- coding: utf-8 -*-
"""
Configuration package for the HWP Helper application.
"""
from .constants import *
from .settings import SettingsManager

__all__ = [
    'SettingsManager',
    'VERSION',
    'APP_NAME',
    'TEMPLATES_DIR',
    'IMAGES_DIR',
    'TEMP_DIR',
    'ASSETS_DIR',
    'ICON_PATH',
    'AI_IMAGE_PATH',
    'SETTINGS_FILE',
    'DEFAULT_APP_WIDTH',
    'MIN_APP_WIDTH_RATIO',
    'DEFAULT_WINDOW_MARGINS',
    'KOICA_PAGE_MARGINS',
    'DOUBLE_SPACE_HIGHLIGHT_COLOR',
    'DEFAULT_SHADE_COLOR',
    'FONT_FAMILIES',
    'GRID_COLUMNS',
    'HWP_FILE_PATTERN',
    'PNG_FILE_PATTERN',
    'TEMP_IMAGE_PATTERN'
]
