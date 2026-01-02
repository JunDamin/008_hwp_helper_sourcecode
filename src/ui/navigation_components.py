# -*- coding: utf-8 -*-
"""
Navigation UI components for the HWP Helper application.
"""
import customtkinter as ctk
from typing import TYPE_CHECKING

from .base_components import ToolTip

if TYPE_CHECKING:
    from ..core.main_window import MainWindow


class NaviBar(ctk.CTkFrame):
    """Navigation bar with buttons for various window management actions."""

    def __init__(self, parent, main_window: 'MainWindow', **kwargs):
        super().__init__(parent, **kwargs)
        self.main_window = main_window
        self.always_on_top = False

        self._create_navigation_buttons()

    def _create_navigation_buttons(self):
        """Create all navigation buttons."""
        self._create_hwp_button()
        self._create_fullscreen_button()
        self._create_halfscreen_button()
        self._create_always_on_top_button()

    def _create_hwp_button(self):
        """Create a button to show the main application window."""
        hwp_btn = ctk.CTkButton(
            self, text="한글보이기", 
            command=self.main_window.show_hwp_window, 
            width=80
        )
        hwp_btn.grid(row=0, column=0, padx=2, pady=2)
        ToolTip(
            hwp_btn, 
            text="연결되어 있는 한글을 보입니다. 연결된 한글이 없으면 새로 엽니다."
        )

    def _create_fullscreen_button(self):
        """Create a button to set the application to fullscreen."""
        fullscreen_btn = ctk.CTkButton(
            self, text="전체화면", 
            command=self.main_window.set_fullscreen, 
            width=80
        )
        fullscreen_btn.grid(row=0, column=1, padx=2, pady=2)
        ToolTip(fullscreen_btn, text="현재 앱 폭에 맞춰 전체화면으로 설정합니다.")

    def _create_halfscreen_button(self):
        """Create a button to set the application to half-screen."""
        halfscreen_btn = ctk.CTkButton(
            self, text="오른쪽화면", 
            command=self.main_window.set_halfscreen, 
            width=80
        )
        halfscreen_btn.grid(row=0, column=2, padx=2, pady=2)
        ToolTip(halfscreen_btn, text="현재 앱 폭에 맞춰 화면의 절반으로 설정합니다.")

    def _create_always_on_top_button(self):
        """Create a button to toggle 'always on top' state."""
        self.always_on_top_btn = ctk.CTkButton(
            self, text="항상 위", 
            command=self._toggle_always_on_top, 
            width=80
        )
        self.always_on_top_btn.grid(row=0, column=3, padx=2, pady=2)
        ToolTip(self.always_on_top_btn, text="창을 항상 위에 놓습니다.")

    def _toggle_always_on_top(self):
        """Toggle the 'always on top' state of the window."""
        self.always_on_top = not self.always_on_top
        self.main_window.attributes('-topmost', self.always_on_top)
        self._update_always_on_top_button_text()
        self.main_window.setup_initial_windows()

    def _update_always_on_top_button_text(self):
        """Update the text of the 'always on top' button based on its state."""
        text = "항상 위 취소" if self.always_on_top else "항상 위"
        self.always_on_top_btn.configure(text=text)
