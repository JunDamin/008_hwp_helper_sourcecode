# -*- coding: utf-8 -*-
"""
Main application class for HWP Helper.
"""
import customtkinter as ctk
from hwpapi.core import App

from ..config import SettingsManager
from ..services import HwpService
from .main_window import MainWindow


class HwpHelperApp:
    """Main application class that coordinates all components."""

    def __init__(self):
        self.settings = SettingsManager()
        self.hwp_app = None
        self.main_window = None
        self._setup_app()

    def _setup_app(self):
        """Setup the application."""
        # Set CustomTkinter appearance
        ctk.set_appearance_mode("dark")
        
        # Initialize HWP application
        self._initialize_hwp_app()
        
        # Create main window
        self.main_window = MainWindow(self.hwp_app, self.settings)

    def _initialize_hwp_app(self):
        """Initialize HWP application connection."""
        hwp_service = HwpService()
        self.hwp_app = hwp_service.check_app()

    def run(self):
        """Run the application."""
        if self.main_window:
            self.main_window.set_fullscreen()
            self.main_window.mainloop()

    def get_main_window(self) -> MainWindow:
        """Get the main window instance."""
        return self.main_window

    def get_settings(self) -> SettingsManager:
        """Get the settings manager."""
        return self.settings

    def get_hwp_app(self) -> App:
        """Get the HWP application instance."""
        return self.hwp_app
