# Cartoon Audio Short — English/Spanish Skills + Optional 3D Kit

This repository distributes two language-specific Claude Skills and an optional 3D rendering kit.

- **Spanish 2D Skill:** works without the 3D kit using the 2D capabilities available in Claude.
- **Spanish 3D Skill:** the Spanish workflow with the 3D kit included; the user can still request a flat 2D video.
- **English 3D Skill:** English by default and packaged with the 3D kit.
- **3D add-on:** adds the `kit/` folder to an already-installed Spanish Skill.

## Repository layout

```text
cartoon-audio-short/
├── README.md
├── README.en.md
├── THIRD_PARTY_NOTICES.md
├── LICENSE-STATUS.md
├── skills/
│   ├── cartoon-audio-short-en/SKILL.md
│   └── cartoon-audio-short-es/SKILL.md
├── kit-3d/
└── scripts/build_packages.py
```

## Build release ZIPs

Requires Python 3.9 or later. From the repository root:

```bash
python scripts/build_packages.py
```

The script builds and validates four archives in `dist/`:

- `Cartoon-Audio-Short-ES-2D.zip`
- `Cartoon-Audio-Short-ES-3D.zip`
- `Cartoon-Audio-Short-EN-3D.zip`
- `Cartoon-Short-Kit-3D-Addon.zip`

The installable Skill archives contain a folder with `SKILL.md` at its root. The 2D-only Spanish package intentionally excludes `kit/`.

## 3D requirements

Node.js 22.6+, Python 3 with `numpy` and `Pillow`, FFmpeg, Playwright with Chromium, and Bash (WSL or Git Bash on Windows). The kit includes its vendored Three.js and `toon.ts` dependencies; it does not automatically install the system tools.

See [README en español](README.md) for detailed installation instructions and package selection. Third-party notices are in `THIRD_PARTY_NOTICES.md`.
