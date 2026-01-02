# -*- coding: utf-8 -*-
"""
Service layer for HWP application operations.
"""
from typing import Optional
import subprocess
from time import sleep
from pathlib import Path
import pywintypes
import win32gui as wg
import win32con
from win32api import GetMonitorInfo, MonitorFromPoint

from hwpapi.core import App, Engines
from hwpapi.classes import CharShape, ParaShape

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
            pass
        
        self._run_hwp()
        while True:
            engines = Engines()
            if len(engines) < 1:
                sleep(1)
                continue
            if isinstance(self.app, App):
                self.app.engine = engines[0]
                break
            self.app = App(dll_path=r"bin/FilePathCheckerModuleExample.dll")
            break
        return self.app
    
    def _run_hwp(self, index: int = 0) -> None:
        """Run HWP application."""
        hwp_paths = list(Path(r"C:\Program Files (x86)\HNC").rglob("hwp.exe"))
        if hwp_paths and len(Engines()) < 1:
            subprocess.Popen(hwp_paths[index])
    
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
        self.app.actions.CharShapeHeightIncrease().run()
    
    def decrease_fontsize(self) -> None:
        """Decrease font size."""
        self.app.actions.CharShapeHeightDecrease().run()
    
    def increase_spacing(self) -> None:
        """Increase character spacing."""
        self.app.actions.CharShapeSpacingIncrease().run()
    
    def decrease_spacing(self) -> None:
        """Decrease character spacing."""
        self.app.actions.CharShapeSpacingDecrease().run()
    
    def set_text_color_red(self) -> None:
        """Set text color to red."""
        self.app.actions.CharShapeTextColorRed().run()
    
    def set_text_color_green(self) -> None:
        """Set text color to green."""
        self.app.actions.CharShapeTextColorGreen().run()
    
    def set_text_color_blue(self) -> None:
        """Set text color to blue."""
        self.app.actions.CharShapeTextColorBlue().run()
    
    def set_text_color_black(self) -> None:
        """Set text color to black."""
        self.app.actions.CharShapeTextColorBlack().run()
    
    def set_text_color_white(self) -> None:
        """Set text color to white."""
        self.app.actions.CharShapeTextColorWhite().run()
    
    # Paragraph formatting
    def align_left(self) -> None:
        """Align paragraph to left."""
        self.app.actions.ParagraphShapeAlignLeft().run()
    
    def align_center(self) -> None:
        """Align paragraph to center."""
        self.app.actions.ParagraphShapeAlignCenter().run()
    
    def align_right(self) -> None:
        """Align paragraph to right."""
        self.app.actions.ParagraphShapeAlignRight().run()
    
    def align_justified(self) -> None:
        """Justify paragraph."""
        self.app.actions.ParagraphShapeAlignJustify().run()
    
    def align_distributed(self) -> None:
        """Distribute paragraph alignment."""
        self.app.actions.ParagraphShapeAlignDistribute().run()
    
    def set_para_indent(self) -> None:
        """Set paragraph indent at caret."""
        self.app.actions.ParagraphShapeIndentAtCaret().run()
    
    def increase_line_spacing(self) -> None:
        """Increase line spacing."""
        self.app.actions.ParagraphShapeIncreaseLineSpacing().run()
    
    def decrease_line_spacing(self) -> None:
        """Decrease line spacing."""
        self.app.actions.ParagraphShapeDecreaseLineSpacing().run()
    
    # Table operations
    def set_cell_border(self, top: int = 1, bottom: int = 1, right: int = 0, 
                       left: int = 0, top_width: float = 0.4, bottom_width: float = 0.4) -> None:
        """Set cell border."""
        self.app.set_cell_border(
            top=top, bottom=bottom, right=right, left=left,
            top_width=top_width, bottom_width=bottom_width
        )
    
    def set_header_style(self) -> None:
        """Set header style for table cells."""
        self.app.set_cell_color(bg_color=(250, 243, 219))
        self.app.set_cell_border(bottom=8, bottom_width=0.5)
    
    def delete_row(self) -> None:
        """Delete table row."""
        action = self.app.actions.TableDeleteRowColumn()
        action.pset.type = 1
        action.run()
    
    def delete_column(self) -> None:
        """Delete table column."""
        action = self.app.actions.TableDeleteRowColumn()
        action.pset.type = 0
        action.run()
    
    # Document operations
    def break_section(self) -> None:
        """Insert section break."""
        self.app.actions.BreakSection().run()
    
    def break_page(self) -> None:
        """Insert page break."""
        self.app.actions.BreakPage().run()
    
    def super_script(self) -> None:
        """Toggle superscript."""
        self.app.actions.CharShapeSuperscript().run()
    
    # Notes and memos
    def insert_endnote(self) -> None:
        """Insert endnote."""
        self.app.actions.InsertEndnote().run()
    
    def insert_footnote(self) -> None:
        """Insert footnote."""
        self.app.actions.InsertFootnote().run()
    
    def insert_memo(self) -> None:
        """Insert memo field."""
        self.app.actions.InsertFieldMemo().run()
    
    def delete_memo(self) -> None:
        """Delete memo field."""
        self.app.actions.DeleteFieldMemo().run()
    
    # Review operations
    def color_double_spaces(self, color: str = "#ffaa11") -> None:
        """Highlight double spaces."""
        self.app.replace_all(
            "  ", "  ",
            old_charshape=CharShape(),
            new_charshape=CharShape(shade_color=color),
            find_reg_exp=True,
        )
    
    def uncolor_double_spaces(self, color: str = "#ffaa11", default_color: int = 4294967295) -> None:
        """Remove double space highlighting."""
        self.app.replace_all(
            " ", " ",
            old_charshape=CharShape(shade_color=color),
            new_charshape=CharShape(shade_color=default_color),
            find_reg_exp=True,
        )
    
    def process_font_families(self, font_families: list) -> None:
        """Process font families to convert bold fonts."""
        for bold_font, fonts in font_families:
            for font in fonts:
                self.app.replace_all(
                    old_charshape=CharShape(font=font, bold=True),
                    new_charshape=CharShape(font=bold_font, bold=False),
                )
                self.app.replace_all(
                    old_charshape=CharShape(font=bold_font, bold=True),
                    new_charshape=CharShape(font=bold_font, bold=False),
                )
