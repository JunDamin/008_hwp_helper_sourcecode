# -*- coding: utf-8 -*-
"""
Service layer for template management operations.
"""
import shutil as sh
from pathlib import Path
from time import sleep
from typing import Dict, List, Tuple, Generator, Optional
import re
from PIL import Image, ImageChops

from hwpapi.core import App
from ..config import TEMPLATES_DIR, IMAGES_DIR, TEMP_DIR, TEMP_IMAGE_PATTERN


class TemplateService:
    """Service for managing HWP templates."""
    
    def __init__(self):
        self._ensure_directories()
    
    def _ensure_directories(self) -> None:
        """Ensure required directories exist."""
        TEMPLATES_DIR.mkdir(exist_ok=True)
        IMAGES_DIR.mkdir(exist_ok=True)
    
    def get_categories(self) -> Dict[str, List[Tuple[str, Path, str, int]]]:
        """Get template categories from images."""
        images = list(IMAGES_DIR.glob("*.png"))
        categories = {}
        
        for image in images:
            category_info = self._parse_image_filename(image)
            if category_info:
                key, value, filename, n = category_info
                components = categories.get(key, [])
                components.append((value, image, filename, n))
                categories[key] = components
        
        return categories
    
    def _parse_image_filename(self, image_path: Path) -> Optional[Tuple[str, str, str, int]]:
        """Parse image filename to extract category information."""
        splited = image_path.stem.split("_")
        if len(splited) == 1:
            splited = [splited[0], "None", "0"]
        
        if len(splited) >= 3:
            key, value, n = splited[0], splited[1], splited[2]
            filename = f"{key}_{value}" if value != "None" else key
            try:
                return key, value, filename, int(n)
            except ValueError:
                return None
        return None
    
    def prettify_filename(self, name: str) -> str:
        """Clean filename by removing invalid characters."""
        result = re.sub(r"[!\"\$\&\'\*\+\,/:;<=>\?@\\^_`{|}~\n]", "_", name)
        return re.sub(r" +", r" ", result)
    
    def update_template(self, app: App, hwp_path: Path) -> Optional[Path]:
        """Update a single template and generate its image."""
        app.open(hwp_path)
        app.actions.MoveDocEnd().run()
        
        # Ensure document ends with blank line
        if app.get_text() != "\r\n":
            app.actions.BreakPara().run()
            app.save()
        
        _, n, _ = app.api.GetPos()
        temp_path = TEMP_DIR / f"{hwp_path.stem}_{n}.png"
        
        # Delete master page info
        app.api.SetMessageBoxMode(0x00010001)
        master_page_delete = app.actions.MasterPageDelete()
        master_page_delete.pset.Duplicate = 0
        master_page_delete.pset.Front = 0
        master_page_delete.pset.type = 0
        master_page_delete.run()
        
        sleep(0.1)
        app.save()
        app.api.SetMessageBoxMode(0xf0000)
        
        # Save as image file
        app.save(temp_path)
        temp_image_path = TEMP_DIR / (temp_path.stem + "001.png")
        
        if temp_image_path.exists():
            cropped = self._crop_background(temp_image_path)
            if cropped:
                final_image_path = IMAGES_DIR / f"{re.sub('001$', '', temp_path.stem)}.png"
                cropped.save(final_image_path)
                return hwp_path
        
        return None
    
    def _crop_background(self, image_path: Path) -> Optional[Image.Image]:
        """Crop background from image."""
        try:
            img = Image.open(image_path)
            bg = Image.new(img.mode, img.size, img.getpixel((0, 0)))
            diff = ImageChops.difference(img, bg)
            diff = ImageChops.add(diff, diff, 2.0, -100)
            bbox = diff.getbbox()
            
            if not bbox:
                return None
            
            # Ensure minimum width
            if bbox[2] - bbox[0] < 300:
                bbox = (bbox[0], bbox[1], bbox[0] + 300, bbox[3])
            
            # Add padding
            bbox = (bbox[0] - 2, bbox[1] - 2, bbox[2] + 2, bbox[3] + 2)
            return img.crop(bbox)
        except Exception:
            return None
    
    def update_all_templates(self) -> Generator[Tuple[int, int], None, None]:
        """Update all templates and generate their images."""
        # Clear old images and create temp folder
        if IMAGES_DIR.is_dir():
            sh.rmtree(IMAGES_DIR)
        if TEMP_DIR.is_dir():
            sh.rmtree(TEMP_DIR)
        
        TEMP_DIR.mkdir()
        IMAGES_DIR.mkdir()
        
        # Convert HWP files to PNG
        hwp_files = list(TEMPLATES_DIR.glob("*.hwp"))
        total_files = len(hwp_files)
        
        app = App(new_app=True, is_visible=False)
        try:
            for i, hwp_file in enumerate(hwp_files):
                self.update_template(app, hwp_file)
                yield i, total_files
        finally:
            app.quit()
            if TEMP_DIR.exists():
                sh.rmtree(TEMP_DIR)
    
    def save_template(self, app: App, category: str, name: str) -> Tuple[bool, str, Optional[Path]]:
        """Save current selection as a template."""
        temp_dir = Path("temp")
        temp_dir.mkdir(exist_ok=True)
        temp_path = temp_dir / "temp.hwp"
        
        try:
            app.save_block(temp_path)
            filename = self.prettify_filename(f"{category}_{name}")
            destination = TEMPLATES_DIR / f"{filename}.hwp"
            
            if destination.exists():
                return False, "같은 이름의 파일이 존재합니다. 다른 이름으로 수정해 주세요.", None
            
            temp_path.rename(destination)
            
            # Update template with temporary app
            temp_app = App(is_visible=False, new_app=True)
            try:
                self.update_template(temp_app, destination)
            finally:
                temp_app.quit()
            
            return True, "템플릿이 성공적으로 저장되었습니다.", destination
            
        except Exception as e:
            return False, f"템플릿 저장 중 오류가 발생했습니다: {str(e)}", None
        finally:
            if temp_dir.exists():
                sh.rmtree(temp_dir)
    
    def delete_template(self, file_path: Path, image_path: Path) -> bool:
        """Delete a template and its associated image."""
        try:
            if file_path.exists():
                file_path.unlink()
            if image_path.exists():
                image_path.unlink()
            return True
        except Exception:
            return False
    
    def rename_template(self, old_file_path: Path, old_image_path: Path, 
                       new_category: str, new_name: str) -> Tuple[bool, str]:
        """Rename a template and its associated image."""
        try:
            new_filename = self.prettify_filename(f"{new_category}_{new_name}")
            new_file_path = TEMPLATES_DIR / f"{new_filename}.hwp"
            
            if new_file_path.exists():
                return False, "같은 이름의 파일이 존재합니다. 다른 이름으로 수정해 주세요."
            
            # Extract image number from old path
            image_number = old_image_path.stem.split("_")[-1]
            new_image_path = IMAGES_DIR / f"{new_filename}_{image_number}.png"
            
            # Rename files
            old_file_path.rename(new_file_path)
            old_image_path.rename(new_image_path)
            
            return True, "템플릿 이름이 성공적으로 변경되었습니다."
            
        except Exception as e:
            return False, f"템플릿 이름 변경 중 오류가 발생했습니다: {str(e)}"
