# -*- coding: utf-8 -*-
"""
Callback service that wraps HWP operations with app checking.
This replaces the old callback.py module with better organization.
"""
from functools import wraps
from hwpapi.core import App
from .hwp_service import HwpService


def back_to_app(func):
    """Decorator to ensure HWP app is active before executing function."""
    @wraps(func)
    def wrapper(*args, **kwargs):
        # Get the app from the first argument (should be HwpActionService or similar)
        if args and hasattr(args[0], 'app'):
            hwp_service = HwpService(args[0].app)
            hwp_service.check_app()
            hwp_service.set_foreground()
        return func(*args, **kwargs)
    return wrapper


class CallbackService:
    """Service that provides callback functions for UI components."""
    
    def __init__(self, hwp_action_service):
        self.action_service = hwp_action_service
    
    @back_to_app
    def increase_fontsize(self):
        return self.action_service.increase_fontsize()
    
    @back_to_app
    def decrease_fontsize(self):
        return self.action_service.decrease_fontsize()
    
    @back_to_app
    def increase_spacing(self):
        return self.action_service.increase_spacing()
    
    @back_to_app
    def decrease_spacing(self):
        return self.action_service.decrease_spacing()
    
    @back_to_app
    def set_red(self):
        return self.action_service.set_text_color_red()
    
    @back_to_app
    def set_green(self):
        return self.action_service.set_text_color_green()
    
    @back_to_app
    def set_blue(self):
        return self.action_service.set_text_color_blue()
    
    @back_to_app
    def set_black(self):
        return self.action_service.set_text_color_black()
    
    @back_to_app
    def set_white(self):
        return self.action_service.set_text_color_white()
    
    @back_to_app
    def align_left(self):
        return self.action_service.align_left()
    
    @back_to_app
    def align_center(self):
        return self.action_service.align_center()
    
    @back_to_app
    def align_right(self):
        return self.action_service.align_right()
    
    @back_to_app
    def align_justified(self):
        return self.action_service.align_justified()
    
    @back_to_app
    def align_distributed(self):
        return self.action_service.align_distributed()
    
    @back_to_app
    def set_para_indent(self):
        return self.action_service.set_para_indent()
    
    @back_to_app
    def increase_line_spacing(self):
        return self.action_service.increase_line_spacing()
    
    @back_to_app
    def decrease_line_spacing(self):
        return self.action_service.decrease_line_spacing()
    
    @back_to_app
    def set_cell_border(self):
        return self.action_service.set_cell_border()
    
    @back_to_app
    def set_header_style(self):
        return self.action_service.set_header_style()
    
    @back_to_app
    def delete_row(self):
        return self.action_service.delete_row()
    
    @back_to_app
    def delete_column(self):
        return self.action_service.delete_column()
    
    @back_to_app
    def break_section(self):
        return self.action_service.break_section()
    
    @back_to_app
    def break_page(self):
        return self.action_service.break_page()
    
    @back_to_app
    def super_script(self):
        return self.action_service.super_script()
    
    @back_to_app
    def insert_endnote(self):
        return self.action_service.insert_endnote()
    
    @back_to_app
    def insert_footnote(self):
        return self.action_service.insert_footnote()
    
    @back_to_app
    def insert_memo(self):
        return self.action_service.insert_memo()
    
    @back_to_app
    def delete_memo(self):
        return self.action_service.delete_memo()
    
    @back_to_app
    def color_doublespace(self):
        return self.action_service.color_double_spaces()
    
    @back_to_app
    def uncolor_doublespace(self):
        return self.action_service.uncolor_double_spaces()
    
    @back_to_app
    def process_font(self):
        from ..config import FONT_FAMILIES
        return self.action_service.process_font_families(FONT_FAMILIES)
