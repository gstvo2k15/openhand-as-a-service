# Changelog  
All notable changes to **Openhand as a Service** are documented here.  
Format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

---

## [0.1.1] - 2025-10-11 - 13:47h  
### Branch  
`fix/pylint-issues`

### Commit  
`Refactor code for full pylint compliance`

### Changed  
- Added module and function docstrings across all files.  
- Broke long text lines exceeding 100 characters.  
- Introduced `main()` entry point for better structure.  
- Unified imports and constants within `ui/gui.py`.  
- Injected dynamic `sys.path` to support repo name with hyphens.  
- Disabled false positives (`import-error`, `wrong-import-position`).  
- Applied DRY and KISS cleanup to all modules.  
- Updated `README.md` with Windows execution section.  

### Fixed  
- Resolved all pylint issues: `C0114`, `C0116`, `C0301`, `E0401`.  
- Achieved **10.00/10 pylint score** in all files (`main.py`, `actions.py`, `ui/gui.py`).  
- Confirmed full runtime compatibility under Windows and Linux.  

### Notes  
Codebase refactored for clarity, consistency, and cross-platform stability.  
Prepares the project for future CI validation and versioned releases.

---

## [0.1.0] - 2025-10-11 - 13:24h  
### Branch  
`master`

### Commit  
`Add initial files`

### Added  
- Initial project setup.  
- Base GUI built with **Tkinter**.  
- Meme display logic using **Pillow**.  
- Audio playback via **pygame**.  
- Defined `actions.py` with three corporate-satire actions.  
- Modular layout: `main.py`, `actions.py`, `ui/gui.py`, and `assets/`.  
- `README.md` including Linux and Windows setup instructions.  
- MIT license file.  

### Notes  
First functional release with working GUI, image, and sound integration.
