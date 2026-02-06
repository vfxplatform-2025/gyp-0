# gyp 0.1 (Major v0)

VFX Platform 2025 compatible build package for gyp.

## Package Information

- **Package Name**: gyp
- **Version**: 0.1
- **Major Version**: 0
- **Repository**: vfxplatform-2025/gyp-0
- **Description**: Generate project build files with GYP (Generate Your Projects)

## Build Instructions

```bash
rez-build -i
```

## Package Structure

```
gyp/
├── 0.1/
│   ├── package.py      # Rez package configuration
│   ├── rezbuild.py     # Build script
│   ├── get_source.sh   # Source download script (if applicable)
│   └── README.md       # This file
```

## Installation

When built with `install` target, installs to: `/core/Linux/APPZ/packages/gyp/0.1`

## Version Strategy

This repository contains **Major Version 0** of gyp. Different major versions are maintained in separate repositories:

- Major v0: `vfxplatform-2025/gyp-0`

## VFX Platform 2025

This package is part of the VFX Platform 2025 initiative, ensuring compatibility across the VFX industry standard software stack.
