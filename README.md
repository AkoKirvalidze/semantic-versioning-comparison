# Semantic Version Comparator

This Python project compares two software version strings using the principles of Semantic Versioning.  
It allows us to determine whether one version is newer, older, or equal to another.


## What This Project Does

- Parses version strings like `1.0.0`, `2.0.0-alpha.1`, or `1.3.5-rc.2`
- Compares versions according to the SemVer specification
- Handles pre-release labels like `alpha`, `beta`, and `rc`
- Provides support for operators like `<`, `>`, and `==` between version objects


## This tool is useful when:
- You need to compare software versions programmatically
- You are implementing your own versioning system

## MAJOR.MINOR.PATCH breakdown
- **MAJOR**: Increases when incompatible API changes are made
- **MINOR**: Increases when functionality is added in a backward-compatible way
- **PATCH**: Increases when backward-compatible bug fixes are made
- **PRERELEASE** (optional): Indicates versions like `alpha`, `beta`, or `rc` before a stable release

### Examples:
- `1.0.0` → Initial stable release  
- `1.0.1` → Bug fix  
- `1.1.0` → New features  
- `2.0.0` → Breaking changes  
- `1.0.0-alpha.1` → Pre-release version

## Files

- `Main.py`: The main program that compares versions
- `Test.py`: In this file I did the same program without a total_ordering decorator
- `README.md`: Project documentation