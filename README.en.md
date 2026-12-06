# Cartoon Audio Short — ES/EN Skills and optional 3D kit

This repository contains two language-specific Skills and a separately distributable 3D rendering kit.

- **Spanish Skill (`Cartoon_audio_short.md`)**: works without the 3D kit using Claude's available native tools for a fully 2D workflow. When the optional `kit/` folder is installed beside its `SKILL.md`, it can also use the 3D pipeline.
- **English Skill (`SKILL.md`)**: distributed with the 3D kit and designed for the 2D-character-in-a-3D-world pipeline.
- **3D kit**: Three.js-based renderer, tools, example project and vendored dependencies.

Run `python scripts/build_packages.py` to create the installable ZIPs in `dist/`. See the Spanish [README](README.md) for package choices and installation details.
