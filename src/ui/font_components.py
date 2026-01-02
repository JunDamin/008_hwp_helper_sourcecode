# -*- coding: utf-8 -*-
"""
Font-related UI components for the HWP Helper application.
"""
import tkinter as tk
import customtkinter as ctk
from customtkinter import CTkFont
from uuid import uuid1
from typing import Dict, Any, Union

from hwpapi.parametersets import CharShape, ParaShape
from hwpapi.core import App

from .base_components import CollapsibleFrame, ToolTip
from ..config import SettingsManager


class FontDisplay(ctk.CTkFrame):
    """A custom tkinter frame for displaying font and paragraph styles."""

    def __init__(self, parent, charshape: CharShape, parashape: ParaShape, **kwargs):
        super().__init__(parent, **kwargs)
        self.charshape = charshape
        self.parashape = parashape
        self._create_font_display()

    def _create_font_display(self):
        """Create and display the font and paragraph style information."""
        hangul_font = self._create_hangul_font(self.charshape)
        self._create_hangul_label(hangul_font)
        self._create_char_info_label(hangul_font)
        self._create_paragraph_label(hangul_font)

    def _create_hangul_font(self, charshape: CharShape) -> CTkFont:
        """Create a font object based on the character shape properties."""
        font_family = getattr(charshape, "FaceNameHangul", "나눔고딕")
        size_pt = getattr(charshape, "Height", 1000) / 100 if getattr(charshape, "Height", None) else 10
        return CTkFont(
            family=font_family,
            size=max(int(size_pt), 10),
            weight="bold" if getattr(charshape, "Bold", 0) else "normal",
            slant="italic" if getattr(charshape, "Italic", 0) else "roman",
            underline=1 if getattr(charshape, "UnderlineType", 0) else 0,
            overstrike=1 if getattr(charshape, "StrikeOutType", 0) else 0,
        )

    def _create_hangul_label(self, hangul_font: CTkFont):
        """Create and display the label for Hangul font."""
        hangul = ctk.CTkLabel(self, text=getattr(self.charshape, "FaceNameHangul", ""), font=hangul_font)
        hangul.grid(row=0, column=0, rowspan=2, padx=3)

    def _create_char_info_label(self, hangul_font: CTkFont):
        """Create and display the label for character style information."""
        char_info_text = (
            f"{(getattr(self.charshape, 'Height', 1000)/100):.01f}pt, "
            f"장평 {getattr(self.charshape, 'RatioHangul', 100)}%, "
            f"자간 {getattr(self.charshape, 'SpacingHangul', 0)}%"
        )
        char_info = ctk.CTkLabel(self, text=char_info_text, font=hangul_font)
        char_info.grid(row=0, column=1, padx=5, pady=3)

    def _create_paragraph_label(self, hangul_font: CTkFont):
        """Create and display the label for paragraph style information."""
        paragraph_text = (
            f"들여쓰기: {getattr(self.parashape, 'Indentation', 0)}, "
            f"줄간격: {getattr(self.parashape, 'LineSpacing', 0)}"
        )
        paragraph = ctk.CTkLabel(self, text=paragraph_text, font=hangul_font)
        paragraph.grid(row=1, column=1, padx=5, pady=3)


class FontStyleBtn(ctk.CTkFrame):
    """A custom tkinter frame for applying, deleting, and displaying font styles."""

    def __init__(self, parent, app: App, settings: SettingsManager, 
                 idx: str, charshape: CharShape, parashape: ParaShape, **kwargs):
        super().__init__(parent, **kwargs)
        self.app = app
        self.settings = settings
        self.idx = idx
        self.charshape = self._prepare_charshape(charshape)
        self.parashape = parashape

        self._setup_ui()

    def _prepare_charshape(self, charshape: CharShape) -> CharShape:
        """Prepare the CharShape object by resetting certain attributes."""
        charshape.SuperScript = 0
        charshape.SubScript = 0
        return charshape

    def _setup_ui(self):
        """Set up the user interface components of the frame."""
        self._create_apply_buttons()
        self._create_delete_button()
        self._create_font_display()

    def _create_apply_buttons(self):
        """Create buttons for applying character and paragraph styles."""
        ctk.CTkButton(
            self, text="둘다적용", command=self._apply_both, width=70
        ).grid(row=0, column=0, pady=5)
        
        ctk.CTkButton(
            self, text="글자적용", command=self._apply_char, width=70
        ).grid(row=0, column=1, pady=5)
        
        ctk.CTkButton(
            self, text="문단적용", command=self._apply_para, width=70
        ).grid(row=1, column=1, pady=5)

    def _create_delete_button(self):
        """Create a button for deleting the font style."""
        ctk.CTkButton(
            self, text="삭제하기", command=self._delete_style, 
            width=70, fg_color="red"
        ).grid(row=1, column=0, pady=5)

    def _create_font_display(self):
        """Create a display area for the font style."""
        FontDisplay(
            self, self.charshape, self.parashape
        ).grid(row=0, rowspan=2, column=2, padx=5, pady=5)

    def _apply_both(self):
        """Apply both character and paragraph styles."""
        self.app.set_charshape(self.charshape)
        self.app.set_parashape(self.parashape)

    def _apply_char(self):
        """Apply only the character style."""
        self.app.set_charshape(self.charshape)

    def _apply_para(self):
        """Apply only the paragraph style."""
        self.app.set_parashape(self.parashape)

    def _delete_style(self):
        """Delete the font style from settings and destroy the button frame."""
        font_styles = self.settings.font_styles
        if self.idx in font_styles:
            del font_styles[self.idx]
            self.settings.font_styles = font_styles
            self.settings.save_settings()
        self.destroy()


class FontStyleBtns(ctk.CTkFrame):
    """A custom tkinter frame for managing font styles."""

    def __init__(self, parent, app: App, settings: SettingsManager, **kwargs):
        super().__init__(parent, **kwargs)
        self.app = app
        self.settings = settings

        self._setup_ui()

    def _setup_ui(self):
        """Set up the user interface components."""
        self._create_collapsible_frame()
        self._create_save_button()
        self._populate_font_styles()

    def _create_collapsible_frame(self):
        """Create a collapsible frame for font styles."""
        self.frame = CollapsibleFrame(self, text="글자서식")
        self.frame.pack(pady=5, fill="x")

    def _create_save_button(self):
        """Create a button to save the current font style."""
        save_btn = ctk.CTkButton(
            self.frame.frame_contents, 
            text="현재 서식 저장", 
            command=self.add_style, 
            fg_color="green"
        )
        save_btn.pack(pady=5)
        ToolTip(
            save_btn, 
            text="현재 커서가 위치의 글자 서식과 문단 서식을 저장합니다."
        )

    def _populate_font_styles(self):
        """Populate the frame with buttons for each saved font style."""
        font_styles = self.settings.font_styles
        for idx, font_style in font_styles.items():
            charshape, parashape = self._create_shapes_from_dict(font_style)
            self._create_font_style_button(idx, charshape, parashape)

    def _create_shapes_from_dict(self, font_style: list) -> tuple:
        """Create CharShape and ParaShape objects from saved font style."""
        charshape = CharShape()
        charshape.update(font_style[0])
        parashape = ParaShape()
        parashape.update(font_style[1])
        return charshape, parashape

    def _create_font_style_button(self, idx: str, charshape: CharShape, parashape: ParaShape):
        """Create a button for a specific font style."""
        FontStyleBtn(
            self.frame.frame_contents, self.app, self.settings, 
            idx, charshape, parashape
        ).pack(pady=5, anchor='w', fill=tk.X)

    def add_style(self):
        """Save the current font style and add a button for it."""
        charshape = self.app.get_charshape()
        parashape = self.app.get_parashape()
        idx = str(uuid1())
        
        font_styles = self.settings.font_styles
        font_styles[idx] = (
            self._yaml_safe_dict(charshape.to_dict()),
            self._yaml_safe_dict(parashape.to_dict()),
        )
        self.settings.font_styles = font_styles
        self.settings.save_settings()

        self._create_font_style_button(idx, charshape, parashape)

    @staticmethod
    def _yaml_safe_dict(data: Dict[str, Any]) -> Dict[str, Union[str, int, float, bool, None, list]]:
        """Filter a parameterset dict to YAML-safe primitive values."""
        safe: Dict[str, Any] = {}

        def is_primitive(val: Any) -> bool:
            return isinstance(val, (str, int, float, bool)) or val is None

        for key, value in data.items():
            if is_primitive(value):
                safe[key] = value
            elif isinstance(value, (list, tuple)) and all(is_primitive(v) for v in value):
                safe[key] = list(value)
            # Skip non-serializable entries (COM wrappers, nested ParameterSets, etc.)
        return safe
