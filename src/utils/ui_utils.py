# -*- coding: utf-8 -*-
"""
Utility functions for UI operations.
"""
import os
import sys
from pathlib import Path
from typing import Optional
import customtkinter as ctk
from PIL import Image


def get_resource_path(relative_path: str) -> Optional[str]:
    """Get absolute path to resource, works for dev and for PyInstaller."""
    if not relative_path:
        return None
    
    if getattr(sys, "frozen", False):
        base_dir = sys._MEIPASS
    else:
        base_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    
    return os.path.join(base_dir, relative_path)


def get_image(image_path: Path) -> ctk.CTkImage:
    """Create CTkImage from path."""
    img = Image.open(image_path)
    return ctk.CTkImage(light_image=img, dark_image=img, size=img.size)


def make_topmost(window) -> None:
    """Make window temporarily topmost."""
    window.attributes('-topmost', 1)
    window.after(1, lambda: window.attributes('-topmost', 0))


def get_screen_ratio(ctk_app) -> float:
    """Get screen scaling ratio."""
    app_width = ctk_app.winfo_screenwidth()
    app_height = ctk_app.winfo_screenheight()
    
    # This should be replaced with proper screen size detection
    from ..services.hwp_service import HwpService
    hwp_service = HwpService()
    _, _, screen_width, screen_height = hwp_service.get_screen_size()
    
    return min(app_width / screen_width, app_height / screen_height)
