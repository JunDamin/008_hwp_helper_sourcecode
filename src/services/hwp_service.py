# -*- coding: utf-8 -*-
"""
Service layer for HWP application operations.
"""
from typing import Optional, Union
import subprocess
from time import sleep
from pathlib import Path
import pywintypes
import win32gui as wg
import win32con
from win32api import GetMonitorInfo, MonitorFromPoint

from hwpapi.core import App, Engines
from hwpapi.parametersets import CharShape, ParaShape
from hwpapi import constants as hwp_const
from hwpapi.functions import convert_to_hwp_color

from ..config import KOICA_PAGE_MARGINS, DEFAULT_WINDOW_MARGINS


class HwpService:
    """Service for managing HWP application operations."""
    
    def __init__(self, app: Optional[App] = None):
        self.app = app
    
    def check_app(self) -> App:
        """Check if HWP app is available and return it."""
        try:
            if self.app:
                self.app.api.PageCount
                return self.app
        except (pywintypes.com_error, AttributeError):
            self.app = None
        
        self._run_hwp()
        # Avoid blocking forever if HWP can't be launched/detected
        for _ in range(30):  # ~30s max wait
            engines = Engines()
            if len(engines) < 1:
                sleep(1)
                continue
            
            if isinstance(self.app, App):
                # Reuse existing app instance with a fresh engine
                self.app.engine = engines[0]
            else:
                # Let hwpapi discover its bundled DLL instead of an old hardcoded path
                self.app = App(engine=engines[0])
            break
        else:
            raise RuntimeError("HWP engine not found after waiting 30 seconds. Please launch HWP manually and retry.")
        return self.app
    
    def _run_hwp(self, index: int = 0) -> None:
        """Run HWP application."""
        hwp_paths = list(Path(r"C:\Program Files (x86)\HNC").rglob("hwp.exe"))
        if hwp_paths and len(Engines()) < 1:
            try:
                subprocess.Popen(hwp_paths[index])
            except Exception:
                # If launch fails, fall back to user launching manually
                pass
    
    def set_foreground(self) -> bool:
        """Set HWP window to foreground."""
        if not self.app:
            return False
        hwnd = self.app.api.XHwpWindows.Active_XHwpWindow.WindowHandle
        return wg.SetForegroundWindow(hwnd)
    
    def show_window(self) -> bool:
        """Show HWP window."""
        if not self.app:
            return False
        hwnd = self.app.api.XHwpWindows.Active_XHwpWindow.WindowHandle
        return wg.ShowWindow(hwnd, 1)
    
    def get_window_position(self, hwnd: int) -> tuple:
        """Get window position and size."""
        rect = wg.GetWindowRect(hwnd)
        x, y = rect[0], rect[1]
        width, height = rect[2] - x, rect[3] - y
        return x, y, width, height
    
    def set_window_position(self, hwnd: int, x: int, y: int, width: int, height: int) -> None:
        """Set window position and size."""
        wg.SetWindowPos(hwnd, win32con.HWND_TOP, x, y, width, height, 0)
    
    def get_screen_size(self) -> tuple:
        """Get screen size and position."""
        x1, y1, x2, y2 = GetMonitorInfo(MonitorFromPoint((0, 0))).get("Work")
        return x1, y1, x2 - x1, y2 - y1
    
    def setup_koica_page(self) -> None:
        """Setup KOICA page margins."""
        if self.app:
            self.app.setup_page(**KOICA_PAGE_MARGINS)
    
    def setup_normal_page(self) -> None:
        """Setup normal page margins."""
        if self.app:
            self.app.setup_page(**DEFAULT_WINDOW_MARGINS)


class HwpActionService:
    """Service for HWP formatting and editing actions."""
    
    def __init__(self, app: App):
        self.app = app
    
    # Character formatting
    def increase_fontsize(self) -> None:
        """Increase font size."""
        self.app.actions.CharShapeHeightIncrease()
    
    def decrease_fontsize(self) -> None:
        """Decrease font size."""
        self.app.actions.CharShapeHeightDecrease()
    
    def increase_spacing(self) -> None:
        """Increase character spacing."""
        self.app.actions.CharShapeSpacingIncrease()
    
    def decrease_spacing(self) -> None:
        """Decrease character spacing."""
        self.app.actions.CharShapeSpacingDecrease()
    
    def set_text_color_red(self) -> None:
        """Set text color to red."""
        self.app.actions.CharShapeTextColorRed()
    
    def set_text_color_green(self) -> None:
        """Set text color to green."""
        self.app.actions.CharShapeTextColorGreen()
    
    def set_text_color_blue(self) -> None:
        """Set text color to blue."""
        self.app.actions.CharShapeTextColorBlue()
    
    def set_text_color_black(self) -> None:
        """Set text color to black."""
        self.app.actions.CharShapeTextColorBlack()
    
    def set_text_color_white(self) -> None:
        """Set text color to white."""
        self.app.actions.CharShapeTextColorWhite()
    
    # Paragraph formatting
    def align_left(self) -> None:
        """Align paragraph to left."""
        self.app.actions.ParagraphShapeAlignLeft()
    
    def align_center(self) -> None:
        """Align paragraph to center."""
        self.app.actions.ParagraphShapeAlignCenter()
    
    def align_right(self) -> None:
        """Align paragraph to right."""
        self.app.actions.ParagraphShapeAlignRight()
    
    def align_justified(self) -> None:
        """Justify paragraph."""
        self.app.actions.ParagraphShapeAlignJustify()
    
    def align_distributed(self) -> None:
        """Distribute paragraph alignment."""
        self.app.actions.ParagraphShapeAlignDistribute()
    
    def set_para_indent(self) -> None:
        """Set paragraph indent at caret."""
        self.app.actions.ParagraphShapeIndentAtCaret()
    
    def increase_line_spacing(self) -> None:
        """Increase line spacing."""
        self.app.actions.ParagraphShapeIncreaseLineSpacing()
    
    def decrease_line_spacing(self) -> None:
        """Decrease line spacing."""
        self.app.actions.ParagraphShapeDecreaseLineSpacing()
    
    # Table operations
    def _coerce_thickness(self, width: Union[float, int, hwp_const.Thickness]) -> hwp_const.Thickness:
        """Convert numeric thickness to hwp Thickness enum."""
        if isinstance(width, hwp_const.Thickness):
            return width
        # Map common numeric inputs to closest enum
        mapping = {
            0.1: hwp_const.Thickness._0_1_mm,
            0.12: hwp_const.Thickness._0_12_mm,
            0.15: hwp_const.Thickness._0_15_mm,
            0.2: hwp_const.Thickness._0_2_mm,
            0.25: hwp_const.Thickness._0_25_mm,
            0.3: hwp_const.Thickness._0_3_mm,
            0.4: hwp_const.Thickness._0_4_mm,
            0.5: hwp_const.Thickness._0_5_mm,
            0.6: hwp_const.Thickness._0_6_mm,
            0.7: hwp_const.Thickness._0_7_mm,
            1.0: hwp_const.Thickness._1_0_mm,
            1.5: hwp_const.Thickness._1_5_mm,
            2.0: hwp_const.Thickness._2_0_mm,
        }
        return mapping.get(round(float(width), 2), hwp_const.Thickness._0_4_mm)

    def set_cell_border(self, top: int = 1, bottom: int = 1, right: int = 0, 
                       left: int = 0, top_width: Union[float, hwp_const.Thickness] = 0.4, bottom_width: Union[float, hwp_const.Thickness] = 0.4) -> None:
        """Set cell border."""
        self.app.set_cell_border(
            top=top, bottom=bottom, right=right, left=left,
            top_width=self._coerce_thickness(top_width),
            bottom_width=self._coerce_thickness(bottom_width)
        )
    
    def set_header_style(self) -> None:
        """Set header style for table cells."""
        try:
            self.app.set_cell_color(bg_color="#FAF3DB")
        except Exception:
            pass
        try:
            self.app.set_cell_border(bottom=8, bottom_width=self._coerce_thickness(0.5))
        except Exception:
            pass
    
    def delete_row(self) -> None:
        """Delete table row."""
        pset = self.app.actions.TableDeleteRowColumn.pset
        pset.Type = 1  # 1 = row
        self.app.actions.TableDeleteRowColumn(pset)
    
    def delete_column(self) -> None:
        """Delete table column."""
        pset = self.app.actions.TableDeleteRowColumn.pset
        pset.Type = 0  # 0 = column
        self.app.actions.TableDeleteRowColumn(pset)
    
    # Document operations
    def break_section(self) -> None:
        """Insert section break."""
        self.app.actions.BreakSection()
    
    def break_page(self) -> None:
        """Insert page break."""
        self.app.actions.BreakPage()
    
    def super_script(self) -> None:
        """Toggle superscript."""
        self.app.actions.CharShapeSuperscript()
    
    # Notes and memos
    def insert_endnote(self) -> None:
        """Insert endnote."""
        self.app.actions.InsertEndnote()
    
    def insert_footnote(self) -> None:
        """Insert footnote."""
        self.app.actions.InsertFootnote()
    
    def insert_memo(self) -> None:
        """Insert memo field."""
        self.app.actions.InsertFieldMemo()
    
    def delete_memo(self) -> None:
        """Delete memo field."""
        self.app.actions.DeleteFieldMemo()
    
    # Review operations
    def color_double_spaces(self, color: str = "#ffaa11") -> None:
        """Highlight double spaces."""
        old_cs = CharShape()
        new_cs = CharShape()
        new_cs.ShadeColor = convert_to_hwp_color(color)
        self.app.replace_all(
            "  ", "  ",
            old_charshape=old_cs,
            new_charshape=new_cs,
            find_reg_exp=True,
        )
    
    def uncolor_double_spaces(self, color: str = "#ffaa11", default_color: int = 4294967295) -> None:
        """Remove double space highlighting."""
        old_cs = CharShape()
        old_cs.ShadeColor = convert_to_hwp_color(color)
        new_cs = CharShape()
        new_cs.ShadeColor = default_color
        self.app.replace_all(
            " ", " ",
            old_charshape=old_cs,
            new_charshape=new_cs,
            find_reg_exp=True,
        )
    
    def process_font_families(self, font_families: list) -> None:
        """Process font families to convert bold fonts."""
        for bold_font, fonts in font_families:
            for font in fonts:
                old_cs = CharShape()
                old_cs.FaceNameHangul = font
                old_cs.Bold = 1
                new_cs = CharShape()
                new_cs.FaceNameHangul = bold_font
                new_cs.Bold = 0
                self.app.replace_all(
                    old_charshape=old_cs,
                    new_charshape=new_cs,
                )
                old_cs_bold = CharShape()
                old_cs_bold.FaceNameHangul = bold_font
                old_cs_bold.Bold = 1
                new_cs_bold = CharShape()
                new_cs_bold.FaceNameHangul = bold_font
                new_cs_bold.Bold = 0
                self.app.replace_all(
                    old_charshape=old_cs_bold,
                    new_charshape=new_cs_bold,
                )
