# -*- coding: utf-8 -*-
"""
Main entry point for HWP Helper application.

This is the refactored version with improved code organization,
better separation of concerns, and reduced coupling between classes.
"""

from src.core import HwpHelperApp


def main():
    """Main entry point for the application."""
    try:
        app = HwpHelperApp()
        app.run()
    except Exception as e:
        print(f"Application error: {e}")
        raise


if __name__ == "__main__":
    main()
