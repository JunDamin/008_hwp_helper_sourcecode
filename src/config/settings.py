# -*- coding: utf-8 -*-
"""
Configuration management for the application.
"""
import yaml
from pathlib import Path
from typing import Dict, Any, Optional
from .constants import SETTINGS_FILE, DEFAULT_APP_WIDTH, DEFAULT_VERSION


class SettingsManager:
    """Manages application settings with YAML persistence."""
    
    def __init__(self, settings_file: Path = SETTINGS_FILE):
        self.settings_file = settings_file
        self._settings: Dict[str, Any] = {}
        self.load_settings()
    
    def load_settings(self) -> None:
        """Load settings from YAML file."""
        try:
            if self.settings_file.exists():
                with open(self.settings_file, encoding='utf-8') as f:
                    self._settings = yaml.safe_load(f) or {}
            else:
                self._settings = self._get_default_settings()
                self.save_settings()
        except Exception as e:
            print(f"Error loading settings: {e}")
            self._settings = self._get_default_settings()
    
    def save_settings(self) -> None:
        """Save current settings to YAML file."""
        try:
            with open(self.settings_file, 'w', encoding='utf-8') as f:
                yaml.safe_dump(self._settings, f, default_flow_style=False)
        except Exception as e:
            print(f"Error saving settings: {e}")
    
    def get(self, key: str, default: Any = None) -> Any:
        """Get a setting value."""
        return self._settings.get(key, default)
    
    def set(self, key: str, value: Any) -> None:
        """Set a setting value."""
        self._settings[key] = value
    
    def get_all(self) -> Dict[str, Any]:
        """Get all settings."""
        return self._settings.copy()
    
    def update(self, updates: Dict[str, Any]) -> None:
        """Update multiple settings."""
        self._settings.update(updates)
    
    def _get_default_settings(self) -> Dict[str, Any]:
        """Get default settings."""
        return {
            "tab": "features",
            "app_width": DEFAULT_APP_WIDTH,
            "app_version": DEFAULT_VERSION,
            "font_styles": {},
            "last_category": None
        }
    
    @property
    def tab(self) -> str:
        """Get current tab setting."""
        return self.get("tab", "features")
    
    @tab.setter
    def tab(self, value: str) -> None:
        """Set current tab setting."""
        self.set("tab", value)
    
    @property
    def app_width(self) -> int:
        """Get app width setting."""
        return self.get("app_width", DEFAULT_APP_WIDTH)
    
    @app_width.setter
    def app_width(self, value: int) -> None:
        """Set app width setting."""
        self.set("app_width", value)
    
    @property
    def font_styles(self) -> Dict[str, Any]:
        """Get font styles setting."""
        return self.get("font_styles", {})
    
    @font_styles.setter
    def font_styles(self, value: Dict[str, Any]) -> None:
        """Set font styles setting."""
        self.set("font_styles", value)
    
    @property
    def last_category(self) -> Optional[str]:
        """Get last category setting."""
        return self.get("last_category")
    
    @last_category.setter
    def last_category(self, value: Optional[str]) -> None:
        """Set last category setting."""
        self.set("last_category", value)
