# -*- coding: utf-8 -*-
"""
Main window class for the HWP Helper application.
"""
import tkinter as tk
import customtkinter as ctk
import win32gui as wg
from PIL import Image, ImageTk
from pathlib import Path

from hwpapi.core import App

from ..config import (
    VERSION, APP_NAME, ICON_PATH, AI_IMAGE_PATH, 
    DEFAULT_APP_WIDTH, MIN_APP_WIDTH_RATIO, SettingsManager
)
from ..services import HwpService
from ..ui import HwpFeatureFrame, CategoryFrame, NaviBar
from ..utils import get_resource_path


class MainWindow(ctk.CTk):
    """Main application window for HWP Helper."""

    def __init__(self, app: App, settings: SettingsManager):
        super().__init__()
        self.app = app
        self.settings = settings
        self.hwp_service = HwpService(app)
        
        self._setup_window()
        self._setup_ui()
        self._setup_initial_windows()

    def _setup_window(self):
        """Setup basic window properties."""
        self.title(f"{APP_NAME} v.{VERSION}")
        icon_path = get_resource_path(str(ICON_PATH))
        if icon_path and Path(icon_path).exists():
            self.iconbitmap(icon_path)
        self.protocol("WM_DELETE_WINDOW", self.on_closing)

    def _setup_ui(self):
        """Setup the user interface components."""
        self._setup_menu()
        self._setup_tabview()
        self._setup_frames()
        self._setup_navigation_bar()

    def _setup_menu(self):
        """Setup the top menu bar."""
        self.menu = ctk.CTkFrame(self)
        self.menu.pack(fill=tk.X)
        self._setup_menu_contents()

    def _setup_menu_contents(self):
        """Setup menu bar contents."""
        # App icon
        ai_image_path = get_resource_path(str(AI_IMAGE_PATH))
        if ai_image_path and Path(ai_image_path).exists():
            try:
                img = Image.open(ai_image_path).resize((50, 50))
                icon_image = ctk.CTkImage(light_image=img, dark_image=img, size=(50, 50))
                icon = ctk.CTkLabel(self.menu, image=icon_image, text="")
                icon.image = icon_image  # keep a reference
                icon.pack(side=tk.LEFT, padx=5, pady=5)
            except Exception:
                pass  # If image loading fails, just skip the icon

        # App title
        header = ctk.CTkLabel(self.menu, text=f"{APP_NAME} v.{VERSION}")
        header.pack(side=tk.LEFT, padx=5, pady=5)

    def _setup_tabview(self):
        """Setup the main tabview."""
        self.tabview = ctk.CTkTabview(master=self)
        self.tabview.pack(padx=1, pady=1, fill="both", expand=True)
        
        self.tabview.add("templates")
        self.tabview.add("features")
        
        # Set initial tab
        self.tabview.set(self.settings.tab)

    def _setup_frames(self):
        """Setup the main content frames."""
        self._setup_template_frame()
        self._setup_feature_frame()

    def _setup_template_frame(self):
        """Setup the template management frame."""
        self.template_frame = CategoryFrame(
            self.tabview.tab("templates"), 
            self.app, 
            self.settings
        )
        self.template_frame.pack(fill="both", expand=True)

    def _setup_feature_frame(self):
        """Setup the feature frame."""
        self.feature_frame = HwpFeatureFrame(
            self.tabview.tab("features"), 
            self.app, 
            self.settings
        )
        self.feature_frame.pack(fill="both", expand=True)

    def _setup_navigation_bar(self):
        """Setup the navigation bar."""
        self.navi_bar = NaviBar(self.menu, self)
        self.navi_bar.pack(side=tk.RIGHT)

    def _setup_initial_windows(self):
        """Setup initial window positioning."""
        _, _, app_width, _ = self.get_window_info()
        x, y, width, height = self.hwp_service.get_screen_size()
        app_x, app_y = x + width - app_width, y
        self.set_window_position(app_x, app_y, width=app_width, height=height)

    def setup_initial_windows(self):
        """Public method to setup initial windows (called from NaviBar)."""
        self._setup_initial_windows()

    def on_closing(self):
        """Handle window closing event."""
        # Save current tab selection
        self.settings.tab = self.tabview.get()
        self.settings.save_settings()
        self.destroy()

    def show_hwp_window(self):
        """Show HWP window."""
        self.hwp_service.check_app()
        self.hwp_service.set_foreground()
        self.hwp_service.show_window()

    def set_fullscreen(self):
        """Set application to fullscreen mode."""
        self.hwp_service.check_app()

        app_width = self.settings.app_width
        _, _, app_width, _ = self.get_window_info()
        self.settings.app_width = app_width

        x, y, width, height = self.hwp_service.get_screen_size()

        app_width = max(width // MIN_APP_WIDTH_RATIO, app_width)
        hwp_width = width - app_width

        hwp_x, hwp_y = x, y
        app_x, app_y = x + hwp_width, y

        if self.app:
            hwnd = self.app.api.XHwpWindows.Active_XHwpWindow.WindowHandle
            self.hwp_service.set_window_position(hwnd, hwp_x, hwp_y, hwp_width, height)
        
        self.set_window_position(app_x, app_y, width=(width - hwp_width), height=height)

    def set_halfscreen(self):
        """Set application to half-screen mode."""
        self.hwp_service.check_app()

        app_width = self.settings.app_width
        _, _, app_width, _ = self.get_window_info()
        self.settings.app_width = app_width

        x, y, width, height = self.hwp_service.get_screen_size()
        x = x + width // 2
        
        hwp_ratio = (width / 2 - app_width) / (width / 2)
        hwp_width = int(max(width / 2 * hwp_ratio, width / 4))
        
        hwp_x, hwp_y = x, y
        app_x, app_y = x + hwp_width, y

        if self.app:
            hwnd = self.app.api.XHwpWindows.Active_XHwpWindow.WindowHandle
            self.hwp_service.set_window_position(hwnd, hwp_x, hwp_y, hwp_width, height)
        
        self.set_window_position(app_x, app_y, width=int(width / 2 - hwp_width), height=height)

    def set_window_position(self, x: int, y: int, width: int, height: int):
        """Set window position and size."""
        self.update_idletasks()
        hwnd = wg.GetParent(self.winfo_id())
        self.hwp_service.set_window_position(hwnd, x, y, width, height)

    def get_window_info(self) -> tuple:
        """Get current window position and size."""
        self.update_idletasks()
        hwnd = wg.GetParent(self.winfo_id())
        return self.hwp_service.get_window_position(hwnd)
