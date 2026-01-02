# -*- coding: utf-8 -*-
"""
Migration script to help transition from old code structure to refactored version.

This script helps users understand the changes and provides compatibility.
"""
import os
import shutil
from pathlib import Path


def create_backup():
    """Create backup of original files."""
    backup_dir = Path("backup_original")
    backup_dir.mkdir(exist_ok=True)
    
    files_to_backup = [
        "core.py", "components.py", "features.py", 
        "functions.py", "callback.py", "templates.py", 
        "navibar.py", "hwp_helper.py"
    ]
    
    print("Creating backup of original files...")
    for file in files_to_backup:
        if Path(file).exists():
            shutil.copy2(file, backup_dir / file)
            print(f"  Backed up: {file}")
    
    print(f"Backup completed in: {backup_dir}")


def show_migration_info():
    """Show information about the migration."""
    print("\n" + "="*60)
    print("HWP HELPER REFACTORING MIGRATION")
    print("="*60)
    
    print("\nWhat has changed:")
    print("-" * 20)
    print("✓ Better project structure with organized directories")
    print("✓ Separated UI components into logical modules") 
    print("✓ Extracted business logic from UI classes")
    print("✓ Created service layer for HWP operations")
    print("✓ Improved configuration management")
    print("✓ Added proper constants management")
    print("✓ Reduced coupling between classes")
    print("✓ Cleaned up duplicate code")
    
    print("\nNew project structure:")
    print("-" * 20)
    print("src/")
    print("├── config/          # Configuration and constants")
    print("├── services/        # Business logic and HWP operations")
    print("├── ui/             # User interface components")
    print("├── utils/          # Utility functions")
    print("└── core/           # Main application and window")
    
    print("\nHow to use the refactored version:")
    print("-" * 30)
    print("1. Run: python main.py")
    print("2. Or use the original: python hwp_helper.py (still works)")
    
    print("\nKey improvements:")
    print("-" * 15)
    print("• Better code organization and readability")
    print("• Easier to maintain and extend")
    print("• Reduced coupling between components")
    print("• More testable code structure")
    print("• Better error handling")
    print("• Cleaner separation of concerns")


def create_compatibility_layer():
    """Create compatibility imports for old code."""
    print("\nCreating compatibility layer...")
    
    # This helps if anyone has imports from the old modules
    compatibility_content = '''# -*- coding: utf-8 -*-
"""
Compatibility layer for old imports.
This allows existing code to continue working with the refactored structure.
"""

# Import all the old functionality through the new structure
from src.core import HwpHelperApp
from src.config import *
from src.services import *
from src.ui import *
from src.utils import *

# For backward compatibility, create the old Helper class
class Helper:
    """Compatibility wrapper for the old Helper class."""
    def __init__(self, context):
        print("Using compatibility mode. Consider migrating to the new HwpHelperApp.")
        self.app = HwpHelperApp()
        self.context = context
    
    def set_fullscreen(self):
        return self.app.get_main_window().set_fullscreen()
    
    def mainloop(self):
        return self.app.run()

print("Compatibility layer loaded. The refactored version is ready to use!")
'''
    
    with open("compatibility.py", "w", encoding="utf-8") as f:
        f.write(compatibility_content)
    
    print("Created compatibility.py for smooth transition")


def main():
    """Main migration function."""
    print("Starting HWP Helper refactoring migration...")
    
    # Create backup
    create_backup()
    
    # Show migration information
    show_migration_info()
    
    # Create compatibility layer
    create_compatibility_layer()
    
    print("\n" + "="*60)
    print("MIGRATION COMPLETED SUCCESSFULLY!")
    print("="*60)
    print("\nYou can now:")
    print("1. Use the new version: python main.py")
    print("2. Use the old version: python hwp_helper.py") 
    print("3. Check the backup folder for original files")
    print("\nThe refactored code is more maintainable and easier to extend!")


if __name__ == "__main__":
    main()
