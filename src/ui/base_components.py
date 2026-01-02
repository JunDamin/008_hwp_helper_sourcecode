# -*- coding: utf-8 -*-
"""
Base UI components for the HWP Helper application.
"""
import tkinter as tk
import customtkinter as ctk
from customtkinter import CTkFont
from PIL import Image, ImageTk
from itertools import count, cycle
from typing import Optional, List, Any, Callable

from ..services import HwpService
from ..utils import get_image


class ImageLabel(tk.Label):
    """A custom tkinter label for displaying images and animations (GIFs)."""

    def __init__(self, parent, **kwargs):
        super().__init__(parent, **kwargs)
        self.frames = None
        self.delay = 100

    def load(self, image_source):
        """Load an image or GIF from the given source."""
        frames, self.delay = self._extract_frames(image_source)
        self.frames = cycle(frames) if frames else None
        self._display_initial_frame(frames)

    def _extract_frames(self, image_source):
        """Extract frames from the given image source."""
        if isinstance(image_source, str):
            image_source = Image.open(image_source)

        frames = []
        delay = 100  # default delay for non-animated images

        try:
            for i in count(1):
                frames.append(ImageTk.PhotoImage(image_source.copy()))
                image_source.seek(i)
                delay = image_source.info.get("duration", delay)
        except EOFError:
            pass

        return frames, delay

    def _display_initial_frame(self, frames):
        """Display the initial frame of the image or GIF."""
        if frames:
            self.config(image=next(self.frames))
            if len(frames) > 1:
                self.next_frame()

    def unload(self):
        """Unload the current image or GIF."""
        self.config(image=None)
        self.frames = None

    def next_frame(self):
        """Display the next frame in the GIF."""
        if self.frames:
            self.config(image=next(self.frames))
            self.after(self.delay, self.next_frame)


class ToolTip:
    """A class to create a tooltip for a given widget."""

    def __init__(self, widget, text: str, gif: Optional[str] = None):
        self.widget = widget
        self.text = text
        self.gif = gif
        self.tooltip_window = None
        self._bind_widget_events()
        self._set_screen_dimensions()

    def _bind_widget_events(self):
        """Bind mouse enter and leave events to the widget."""
        self.widget.bind("<Enter>", self._show_tooltip)
        self.widget.bind("<Leave>", self._hide_tooltip)

    def _set_screen_dimensions(self):
        """Set screen dimensions for positioning the tooltip."""
        hwp_service = HwpService()
        _, _, self.screen_width, self.screen_height = hwp_service.get_screen_size()

    def _show_tooltip(self, event=None):
        """Show the tooltip."""
        x, y, width, height = self._calculate_tooltip_position()
        self._create_tooltip_window(x, y, width, height)

    def _calculate_tooltip_position(self):
        """Calculate the position of the tooltip based on the widget's position."""
        self.widget.update_idletasks()
        x, y, width, height = self.widget.bbox("insert")
        x += self.widget.winfo_rootx()
        y += self.widget.winfo_rooty() + height
        return x, y, width, height

    def _create_tooltip_window(self, x, y, width, height):
        """Create the tooltip window at the calculated position."""
        self.tooltip_window = tw = tk.Toplevel(self.widget)
        tw.wm_overrideredirect(True)

        self._add_tooltip_content(tw)
        self._adjust_tooltip_position(tw, x, y, width, height)

    def _add_tooltip_content(self, tooltip_window):
        """Add text and optional GIF to the tooltip window."""
        label = tk.Label(
            tooltip_window, text=self.text, background="#dddddd", 
            wraplength=350, font=15, pady=5
        )
        label.pack(pady=10)
        if self.gif:
            imagelabel = ImageLabel(tooltip_window)
            imagelabel.pack()
            imagelabel.load(self.gif)

    def _adjust_tooltip_position(self, tooltip_window, x, y, width, height):
        """Adjust the tooltip position to fit within the screen."""
        tooltip_window.update_idletasks()
        tw_width = tooltip_window.winfo_width()
        tw_height = tooltip_window.winfo_height()
        
        if x + tw_width > self.screen_width:
            x -= (tw_width - width)
        if y + tw_height > self.screen_height:
            y -= (tw_height + height)

        tooltip_window.wm_geometry(f"+{x}+{y}")

    def _hide_tooltip(self, event=None):
        """Hide the tooltip."""
        if self.tooltip_window:
            self.tooltip_window.destroy()
            self.tooltip_window = None


class CollapsibleFrame(ctk.CTkFrame):
    """A custom tkinter frame that can be collapsed or expanded."""

    def __init__(self, parent=None, text: str = "Toggle", n_columns: int = 1, **kwargs):
        super().__init__(parent, **kwargs)
        self._next_row = 0
        self.n_columns = n_columns

        self._create_toggle_button(text)
        self._create_content_frame()

    def _create_toggle_button(self, text: str):
        """Create the toggle button."""
        self.button_toggle = ctk.CTkButton(
            self, text=text, command=self._toggle, border_spacing=1
        )
        self.button_toggle.pack(fill=tk.X, anchor='w')

    def _create_content_frame(self):
        """Create the frame that holds the collapsible content."""
        self.frame_contents = ctk.CTkFrame(self)
        self.frame_contents.pack(fill=tk.X, anchor='w')

    def _toggle(self):
        """Toggle the visibility of the content frame."""
        if self.frame_contents.winfo_viewable():
            self.frame_contents.pack_forget()
        else:
            self.frame_contents.pack(fill=tk.X, anchor='w')

    def collapse(self):
        """Collapse the frame contents."""
        self.frame_contents.pack_forget()

    def add_widget(self, widget, **grid_kwargs):
        """Add a widget to the content frame in a grid layout."""
        row, col = self._calculate_grid_position()
        widget.grid(row=row, column=col, **grid_kwargs)

    def _calculate_grid_position(self):
        """Calculate the next grid position for a widget."""
        row = self._next_row // self.n_columns
        col = self._next_row % self.n_columns
        self._next_row += 1
        return row, col


class GridFrame(ctk.CTkFrame):
    """A custom tkinter frame that automatically arranges added widgets in a grid layout."""

    def __init__(self, parent=None, n_columns: int = 1, **kwargs):
        super().__init__(parent, **kwargs)
        self._widget_count = 0
        self._n_columns = n_columns

    def add_widget(self, widget, **grid_kwargs):
        """Add a widget to the frame in the next available grid position."""
        row, column = self._calculate_next_grid_position()
        widget.grid(row=row, column=column, **grid_kwargs)
        self._widget_count += 1

    def _calculate_next_grid_position(self):
        """Calculate the grid position for the next widget."""
        row = self._widget_count // self._n_columns
        column = self._widget_count % self._n_columns
        return row, column


class ConfirmDialog(ctk.CTkToplevel):
    """A confirmation dialog window."""

    def __init__(self, parent, text: str, command: Callable, **kwargs):
        super().__init__(parent, **kwargs)
        self.title("확인")
        self._setup_ui(text, command)
        self.attributes('-topmost', 1)

    def _setup_ui(self, text: str, command: Callable):
        """Set up the user interface components of the dialog."""
        self._create_label(text)
        self._create_confirm_button(command)
        self._create_cancel_button()

    def _create_label(self, text: str):
        """Create a label displaying the confirmation text."""
        ctk.CTkLabel(self, text=text).grid(
            row=0, column=0, columnspan=2, pady=2, padx=2
        )

    def _create_confirm_button(self, command: Callable):
        """Create a confirm button."""
        ctk.CTkButton(self, text="확인", command=command).grid(
            row=1, column=0, pady=2, padx=2
        )

    def _create_cancel_button(self):
        """Create a cancel button."""
        ctk.CTkButton(self, text="취소", command=self.destroy).grid(
            row=1, column=1, pady=2, padx=2
        )
