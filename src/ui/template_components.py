# -*- coding: utf-8 -*-
"""
Template-related UI components for the HWP Helper application.
"""
import tkinter as tk
import customtkinter as ctk
from pathlib import Path
from typing import Optional

from hwpapi.core import App

from .base_components import CollapsibleFrame, ToolTip, ConfirmDialog
from ..services import TemplateService, HwpService
from ..config import SettingsManager
from ..utils import get_image, make_topmost


class AddTemplateForm(ctk.CTkToplevel):
    """Form for adding a new template."""

    def __init__(self, parent, app: App, settings: SettingsManager, 
                 template_service: TemplateService, callback=None):
        super().__init__(parent)
        self.app = app
        self.settings = settings
        self.template_service = template_service
        self.callback = callback
        self._setup_ui()
        make_topmost(self)

    def _setup_ui(self):
        """Set up the user interface for the form."""
        self._create_intro_label()
        self._create_form_fields()
        self._create_add_button()

    def _create_intro_label(self):
        """Create the introductory label."""
        self.intro = ctk.CTkLabel(self, text="아래 항목들을 채우고 버튼을 눌러주세요.")
        self.intro.grid(row=0, column=0, columnspan=2, padx=5, pady=5)

    def _create_form_fields(self):
        """Create the input fields for category and name."""
        ctk.CTkLabel(self, text="구분").grid(row=1, column=0)
        ctk.CTkLabel(self, text="제목").grid(row=2, column=0)

        self.category = ctk.CTkEntry(self, placeholder_text="구분명을 입력하세요.")
        self.name = ctk.CTkEntry(self, placeholder_text="제목을 입력하세요.")
        self._prefill_category()

        self.category.grid(row=1, column=1, pady=5, padx=5)
        self.name.grid(row=2, column=1, pady=5, padx=5)

    def _prefill_category(self):
        """Prefill the category field if a last category is available."""
        last_category = self.settings.last_category
        if last_category:
            self.category.insert(0, last_category)

    def _create_add_button(self):
        """Create the 'add' button."""
        self.add_btn = ctk.CTkButton(self, text="반영하기", command=self.add_template)
        self.add_btn.grid(row=3, column=0, columnspan=2, pady=5)

    def add_template(self):
        """Handle the addition of a new template."""
        category = self.category.get().strip()
        name = self.name.get().strip()
        
        if not category or not name:
            self.intro.configure(text="구분과 제목을 모두 입력해주세요.")
            return
        
        self.intro.configure(text="작업중입니다. 이는 다소 시간이 소요될 수 있습니다.")
        self.update()
        
        success, message, _ = self.template_service.save_template(self.app, category, name)
        
        if success:
            self.settings.last_category = category
            self.settings.save_settings()
            if self.callback:
                self.callback()
            self.destroy()
        else:
            self.intro.configure(text=message)


class TemplateControl(ctk.CTkFrame):
    """A custom tkinter frame for controlling template actions such as delete and rename."""

    def __init__(self, parent, text: str, file_path: Path, image_path: Path, 
                 template_service: TemplateService, refresh_callback=None, **kwargs):
        super().__init__(parent, **kwargs)
        self.text = text
        self.file_path = file_path
        self.image_path = image_path
        self.template_service = template_service
        self.refresh_callback = refresh_callback

        self._setup_ui()

    def _setup_ui(self):
        """Set up the user interface components."""
        self._create_delete_button()
        self._create_template_label()
        self._create_rename_button()

    def _create_delete_button(self):
        """Create a button for deleting the template."""
        delete_button = ctk.CTkButton(self, text="삭제", command=self._confirm_delete)
        delete_button.grid(row=0, column=0, pady=2, padx=2)

    def _create_template_label(self):
        """Create a label displaying the template's name and image."""
        template_label = ctk.CTkLabel(
            self, text=self.text, image=get_image(self.image_path), compound="bottom"
        )
        template_label.grid(row=0, column=1, rowspan=2, pady=2, padx=2)

    def _create_rename_button(self):
        """Create a button for renaming the template."""
        rename_button = ctk.CTkButton(self, text="이름 바꾸기", command=self._open_rename_form)
        rename_button.grid(row=1, column=0, pady=2, padx=2)

    def _confirm_delete(self):
        """Display a confirmation dialog before deleting the template."""
        ConfirmDialog(self, text="삭제하시겠습니까?", command=self._delete_template)

    def _open_rename_form(self):
        """Open a form to rename the template."""
        RenameTemplateForm(
            self, self.file_path, self.image_path, 
            self.template_service, self.refresh_callback
        )

    def _delete_template(self):
        """Delete the template files and refresh."""
        success = self.template_service.delete_template(self.file_path, self.image_path)
        if success and self.refresh_callback:
            self.refresh_callback()


class RenameTemplateForm(ctk.CTkToplevel):
    """A form for renaming a template."""

    def __init__(self, parent, file_path: Path, image_path: Path, 
                 template_service: TemplateService, refresh_callback=None):
        super().__init__(parent)
        self.file_path = file_path
        self.image_path = image_path
        self.template_service = template_service
        self.refresh_callback = refresh_callback

        self._setup_ui()
        self.attributes('-topmost', 1)

    def _setup_ui(self):
        """Set up the user interface components of the form."""
        self.intro = ctk.CTkLabel(self, text="아래 항목들을 바꾸고 버튼을 눌러주세요.")
        self.intro.grid(row=0, column=0, columnspan=2, padx=5, pady=5)
        self._create_labels_and_entries()
        self._create_rename_button()

    def _create_labels_and_entries(self):
        """Create labels and entries for renaming the template."""
        ctk.CTkLabel(self, text="구분").grid(row=1, column=0)
        ctk.CTkLabel(self, text="제목").grid(row=2, column=0)

        self.category, self.name = self._get_current_names()
        self.category.grid(row=1, column=1, pady=5, padx=5)
        self.name.grid(row=2, column=1, pady=5, padx=5)

    def _get_current_names(self):
        """Get the current names from the file path and populate the entries."""
        names = self.file_path.stem.split("_")
        category, name = (names[0], names[1]) if len(names) >= 2 else (names[0], names[0])
        
        category_entry = ctk.CTkEntry(self, placeholder_text="구분명을 입력하세요.")
        name_entry = ctk.CTkEntry(self, placeholder_text="제목을 입력하세요.")
        
        category_entry.insert(0, category)
        name_entry.insert(0, name)
        
        return category_entry, name_entry

    def _create_rename_button(self):
        """Create a button for renaming the template."""
        ctk.CTkButton(
            self, text="반영하기", command=self.rename_template
        ).grid(row=3, column=0, columnspan=2, pady=5)

    def rename_template(self):
        """Rename the template based on user input."""
        new_category = self.category.get().strip()
        new_name = self.name.get().strip()
        
        if not new_category or not new_name:
            self.intro.configure(text="구분과 제목을 모두 입력해주세요.")
            return
        
        success, message = self.template_service.rename_template(
            self.file_path, self.image_path, new_category, new_name
        )
        
        if success:
            if self.refresh_callback:
                self.refresh_callback()
            self.destroy()
        else:
            self.intro.configure(text=message)


class CategoryFrame(ctk.CTkFrame):
    """A frame that displays template categories."""

    def __init__(self, parent, app: App, settings: SettingsManager, **kwargs):
        super().__init__(parent, **kwargs)
        self.app = app
        self.settings = settings
        self.template_service = TemplateService()
        self.hwp_service = HwpService(app)
        
        self.template_frame = ctk.CTkScrollableFrame(self)
        self.template_frame.pack(fill="both", expand=True)
        self._initialize_frames()

    def _initialize_frames(self):
        """Initialize the frame components."""
        self._create_header_frame()
        self._create_add_template_button()
        self._create_update_template_button()
        self._populate_category_frames()

    def _create_header_frame(self):
        """Create the header frame for buttons."""
        self.frame_header = ctk.CTkFrame(self.template_frame)
        self.frame_header.pack()

    def _create_add_template_button(self):
        """Create button for adding templates."""
        add_template_btn = ctk.CTkButton(
            self.frame_header,
            text="선택영역 탬플릿 추가",
            command=self.add_template,
            fg_color="green",
        )
        add_template_btn.grid(row=1, column=0, columnspan=2, padx=2, pady=2, sticky="nesw")
        ToolTip(add_template_btn, "한글에서 현재 선택중인 영역을 탬플릿으로 추가합니다.")

    def _create_update_template_button(self):
        """Create button for updating templates."""
        update_btn = ctk.CTkButton(
            self.frame_header,
            text="탬플릿 관리",
            command=self.update_templates,
            fg_color="green",
        )
        update_btn.grid(row=1, column=2, pady=2, padx=2)
        ToolTip(
            update_btn, 
            text="탬플릿 이름을 수정하거나 삭제, 또는 templates 폴더에 있는 내용으로 전체를 업데이트 합니다."
        )

    def _populate_category_frames(self):
        """Populate the frame with category sections."""
        categories = self.template_service.get_categories()
        for key, value in categories.items():
            cframe = CollapsibleFrame(self.template_frame, key)
            cframe.pack(fill=tk.X, padx=2, pady=2, anchor="nw")
            
            for text, image_path, filename, n in value:
                btn = self._create_category_button(cframe, text, image_path, filename, n)
                cframe.add_widget(btn, sticky="w")
            
            cframe.collapse()

    def _create_category_button(self, parent_frame, text: str, image_path: Path, 
                              filename: str, n: int):
        """Create a button for a template category."""
        path = f"templates/{filename}.hwp"
        image = get_image(image_path)
        return ctk.CTkButton(
            parent_frame.frame_contents,
            text=text,
            command=self._make_template_func(path, n),
            fg_color="transparent",
            image=image,
            compound="bottom",
        )

    def _make_template_func(self, path: str, n: int):
        """Create a function to insert template."""
        def func():
            self.hwp_service.check_app()
            self.hwp_service.set_foreground()
            self.app.insert_file(path)
            for _ in range(n):
                self.app.move("NextPara")

        return func

    def add_template(self):
        """Open the add template form."""
        AddTemplateForm(
            self, self.app, self.settings, 
            self.template_service, self.refresh
        ).focus()

    def update_templates(self):
        """Open the update templates form."""
        UpdateTemplateForm(self, self.template_service, self.refresh).focus()

    def refresh(self):
        """Refresh the template display."""
        for child in self.template_frame.winfo_children():
            child.destroy()
        self._initialize_frames()


class UpdateTemplateForm(ctk.CTkToplevel):
    """Form for updating templates."""

    def __init__(self, parent, template_service: TemplateService, refresh_callback=None):
        super().__init__(parent)
        self.geometry("800x1000")
        self.template_service = template_service
        self.refresh_callback = refresh_callback

        self._initialize_ui()
        make_topmost(self)

    def _initialize_ui(self):
        """Initialize the UI components."""
        self._create_guide_label()
        self._create_update_button()
        self._create_progress_bar()
        self._create_scrollable_frame()
        self._populate_categories()

    def _create_guide_label(self):
        """Create the guide label."""
        guide_text = """update 버튼을 누르면 templates 폴더에 있는 한글 파일을 template화 하여 넣어 놓습니다. 
        분류하는 방법은 언더바를 기준으로 진행되며 언더바 이전의 단어는 카테고리로, 그 이후 단어는 이름으로 사용하게 됩니다."""
        self.guide = ctk.CTkLabel(self, text=guide_text, wraplength=600, justify="left")
        self.guide.pack(pady=5, padx=5)

    def _create_update_button(self):
        """Create the update button."""
        self.update_btn = ctk.CTkButton(self, text="update", command=self.update_templates)
        self.update_btn.pack(pady=5)

    def _create_progress_bar(self):
        """Create the progress bar."""
        self.progress_bar = ctk.CTkProgressBar(self)

    def _create_scrollable_frame(self):
        """Create the scrollable frame."""
        self.template_frame = ctk.CTkScrollableFrame(self)
        self.template_frame.pack(fill="both", expand=True)

    def _populate_categories(self):
        """Populate the categories."""
        categories = self.template_service.get_categories()
        for key, value in categories.items():
            cframe = CollapsibleFrame(self.template_frame, key)
            cframe.pack(fill=tk.X, pady=5, padx=5, anchor="w")
            
            for text, image_path, filename, n in value:
                path = Path(f"templates/{filename}.hwp")
                cframe.add_widget(
                    TemplateControl(
                        cframe.frame_contents,
                        text=text,
                        file_path=path,
                        image_path=image_path,
                        template_service=self.template_service,
                        refresh_callback=self.refresh,
                    ),
                    sticky="w",
                )

    def refresh(self):
        """Refresh the template display."""
        for child in self.template_frame.winfo_children():
            child.destroy()
        self._populate_categories()

    def update_templates(self):
        """Update all templates."""
        self.update_btn.destroy()
        self.progress_bar.pack(padx=10, pady=10)
        self.progress_bar.set(0)
        self.update()
        
        for i, n in self.template_service.update_all_templates():
            progress = i / max(n - 1, 1)
            self.progress_bar.set(progress)
            self.update()
        
        self.progress_bar.pack_forget()
        self.refresh()
        if self.refresh_callback:
            self.refresh_callback()
        self.destroy()
