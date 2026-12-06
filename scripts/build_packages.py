#!/usr/bin/env python3
"""Build installable language-specific Skill ZIPs and the optional 3D add-on."""
from pathlib import Path
import shutil
import zipfile
import tempfile

ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / "dist"
KIT = ROOT / "kit-3d"
EN_SKILL = ROOT / "skills" / "cartoon-audio-short-en" / "SKILL.md"
ES_SKILL = ROOT / "skills" / "cartoon-audio-short-es" / "Cartoon_audio_short.md"


def zip_tree(source: Path, archive: Path, arc_prefix: str | None = None) -> None:
    archive.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(archive, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=8) as zf:
        for item in sorted(source.rglob("*")):
            if item.is_file():
                rel = item.relative_to(source)
                name = str(Path(arc_prefix) / rel) if arc_prefix else str(rel)
                zf.write(item, name)


def package_skill(name: str, skill_source: Path, include_kit: bool, output: str) -> None:
    with tempfile.TemporaryDirectory(prefix="cartoon-skill-") as tmp:
        temp = Path(tmp)
        skill_dir = temp / name
        skill_dir.mkdir()
        shutil.copy2(skill_source, skill_dir / "SKILL.md")
        if include_kit:
            shutil.copytree(KIT, skill_dir / "kit")
        zip_tree(temp, DIST / output)


def main() -> None:
    if not EN_SKILL.is_file() or not ES_SKILL.is_file():
        raise SystemExit("No se encontraron los dos documentos fuente del Skill.")
    if not (KIT / "vendor" / "three.module.js").is_file() or not (KIT / "vendor" / "toon.ts").is_file():
        raise SystemExit("El kit 3D no está completo: faltan bibliotecas vendorizadas.")
    DIST.mkdir(exist_ok=True)
    package_skill("cartoon-audio-short-es", ES_SKILL, False, "Cartoon-Audio-Short-ES-2D.zip")
    package_skill("cartoon-audio-short-es", ES_SKILL, True, "Cartoon-Audio-Short-ES-3D.zip")
    package_skill("cartoon-audio-short-en", EN_SKILL, True, "Cartoon-Audio-Short-EN-3D.zip")

    # Add-on archive has a top-level kit/ folder. Extract it into the installed Spanish Skill folder.
    addon_temp = DIST / "_addon_tmp"
    if addon_temp.exists():
        shutil.rmtree(addon_temp)
    addon_temp.mkdir()
    shutil.copytree(KIT, addon_temp / "kit")
    (addon_temp / "INSTALL.txt").write_text(
        "Para agregar 3D al Skill español: extrae la carpeta kit/ de este paquete dentro de la carpeta instalada del Skill español, al mismo nivel que SKILL.md.\n",
        encoding="utf-8",
    )
    zip_tree(addon_temp, DIST / "Cartoon-Short-Kit-3D-Addon.zip")
    shutil.rmtree(addon_temp)

    print("Paquetes creados:")
    for f in sorted(DIST.glob("*.zip")):
        print(f"- {f.name} ({f.stat().st_size:,} bytes)")

if __name__ == "__main__":
    main()
