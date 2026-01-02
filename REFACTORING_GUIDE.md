# HWP Helper - Refactored Code Structure

This document explains the refactored code structure and improvements made to enhance readability and reduce coupling between classes.

## 🏗️ New Project Structure

```
src/
├── config/              # Configuration management
│   ├── __init__.py
│   ├── constants.py     # Application constants
│   └── settings.py      # Settings management
├── services/            # Business logic layer
│   ├── __init__.py
│   ├── hwp_service.py   # HWP application operations
│   ├── template_service.py  # Template management
│   └── callback_service.py  # Callback wrappers
├── ui/                  # User interface components
│   ├── __init__.py
│   ├── base_components.py   # Basic UI components
│   ├── font_components.py   # Font-related UI
│   ├── template_components.py  # Template UI
│   ├── feature_components.py   # Feature buttons UI
│   └── navigation_components.py  # Navigation bar
├── utils/               # Utility functions
│   ├── __init__.py
│   └── ui_utils.py      # UI utility functions
└── core/                # Application core
    ├── __init__.py
    ├── main_window.py   # Main window class
    └── application.py   # Main application class
```

## 🔧 Key Improvements

### 1. **Better Separation of Concerns**
- **UI Components**: Only handle user interface logic
- **Services**: Handle business logic and HWP operations
- **Config**: Centralized configuration management
- **Utils**: Reusable utility functions

### 2. **Reduced Coupling**
- Components no longer directly depend on each other
- Services act as intermediaries
- Dependency injection used for better testability

### 3. **Enhanced Readability**
- Clear naming conventions
- Logical file organization
- Better documentation and type hints
- Consistent code structure

### 4. **Improved Maintainability**
- Modular design makes it easy to modify individual components
- Clear interfaces between layers
- Better error handling
- Easier to add new features

## 🚀 Usage

### Running the Application

**New refactored version:**
```bash
python main.py
```

**Original version (still works):**
```bash
python hwp_helper.py
```

### Migration

Run the migration script to create backups and compatibility layer:
```bash
python migrate_to_refactored.py
```

## 📁 File Mapping

| Old File | New Location | Purpose |
|----------|--------------|---------|
| `core.py` | `src/core/main_window.py` | Main window logic |
| `components.py` | `src/ui/base_components.py`, `src/ui/font_components.py` | UI components |
| `features.py` | `src/ui/feature_components.py` | Feature buttons |
| `templates.py` | `src/ui/template_components.py` | Template management UI |
| `navibar.py` | `src/ui/navigation_components.py` | Navigation bar |
| `callback.py` | `src/services/callback_service.py`, `src/services/hwp_service.py` | Business logic |
| `functions.py` | `src/services/`, `src/utils/` | Various utilities and services |
| `hwp_helper.py` | `main.py`, `src/core/application.py` | Application entry point |

## 🔍 Architecture Overview

```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   UI Layer      │    │  Service Layer  │    │  Config Layer   │
│                 │    │                 │    │                 │
│ • Components    │───▶│ • HwpService    │───▶│ • Constants     │
│ • Forms         │    │ • TemplateService│    │ • Settings      │
│ • Navigation    │    │ • ActionService │    │                 │
└─────────────────┘    └─────────────────┘    └─────────────────┘
         │                       │
         │                       │
         ▼                       ▼
┌─────────────────┐    ┌─────────────────┐
│   Core Layer    │    │  Utils Layer    │
│                 │    │                 │
│ • Application   │    │ • UI Utils      │
│ • Main Window   │    │ • Helpers       │
└─────────────────┘    └─────────────────┘
```

## 🎯 Benefits

1. **Easier Testing**: Services can be tested independently
2. **Better Extensibility**: New features can be added without affecting existing code
3. **Improved Debugging**: Clear separation makes it easier to locate issues
4. **Better Documentation**: Each module has a clear purpose
5. **Team Development**: Multiple developers can work on different parts simultaneously

## 🔄 Backward Compatibility

The original files remain untouched, so existing workflows continue to work. The refactored version runs alongside the original code.

## 🛠️ Development Guidelines

When adding new features:

1. **UI Logic**: Add to appropriate UI component in `src/ui/`
2. **Business Logic**: Add to relevant service in `src/services/`
3. **Configuration**: Add constants to `src/config/constants.py`
4. **Utilities**: Add to `src/utils/`

## 📝 Notes

- All original functionality is preserved
- Performance improvements through better code organization
- Memory usage optimized through proper separation of concerns
- Error handling improved throughout the application

---

*This refactored version maintains 100% compatibility while providing a much cleaner and more maintainable codebase.*
