#!/usr/bin/env python3
"""Build installable Cartoon Audio Short Skills and the optional 3D add-on."""
from __future__ import annotations

from pathlib import Path, PurePosixPath
import shutil
import tempfile
import zipfile

ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / "dist"
KIT = ROOT / "kit-3d"
EN_SKILL = ROOT / "skills" / "cartoon-audio-short-en" / "SKILL.md"
ES_SKILL = ROOT / "skills" / "cartoon-audio-short-es" / "SKILL.md"

EXCLUDED_DIRS = {"__pycache__", ".git", "node_modules", ".venv", "venv"}
EXCLUDED_SUFFIXES = {".pyc", ".pyo", ".DS_Store"}


def is_package_file(path: Path) -> bool:
    if any(part in EXCLUDED_DIRS for part in path.parts):
        return False
    if path.name in {".DS_Store", "Thumbs.db"}:
        return False
    if path.suffix.lower() in EXCLUDED_SUFFIXES:
        return False
    return path.is_file()


def zip_tree(source: Path, archive: Path) -> None:
    """Zip a directory with POSIX paths, excluding caches and local tooling state."""
    archive.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(
        archive, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=8
    ) as zf:
        for item in sorted(source.rglob("*")):
            if not is_package_file(item):
                continue
            rel = PurePosixPath(*item.relative_to(source).parts)
            zf.write(item, rel.as_posix())


def validate_skill_file(path: Path, expected_name: str) -> None:
    if not path.is_file():
        raise SystemExit(f"No se encontró el Skill: {path.relative_to(ROOT)}")
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        raise SystemExit(f"Falta el encabezado YAML al inicio de {path.name}.")
    header = text.split("---", 2)[1]
    if f"name: {expected_name}" not in header:
        raise SystemExit(
            f"El campo name de {path.relative_to(ROOT)} debe ser {expected_name}."
        )
    if "description:" not in header:
        raise SystemExit(f"Falta description en {path.relative_to(ROOT)}.")


def package_skill(
    folder_name: str, skill_source: Path, include_kit: bool, output_name: str
) -> Path:
    with tempfile.TemporaryDirectory(prefix="cartoon-skill-") as tmp:
        temp = Path(tmp)
        skill_dir = temp / folder_name
        skill_dir.mkdir(parents=True)
        # Both installable Skills must expose SKILL.md at the package root.
        shutil.copy2(skill_source, skill_dir / "SKILL.md")
        if include_kit:
            shutil.copytree(KIT, skill_dir / "kit", ignore=shutil.ignore_patterns(
                "__pycache__", "*.pyc", "*.pyo", ".DS_Store", "Thumbs.db"
            ))
        output = DIST / output_name
        zip_tree(temp, output)
    return output


def build_addon() -> Path:
    """Build the kit-only archive; extract its kit/ folder beside the Spanish SKILL.md."""
    with tempfile.TemporaryDirectory(prefix="cartoon-3d-addon-") as tmp:
        temp = Path(tmp)
        addon = temp / "kit"
        shutil.copytree(KIT, addon, ignore=shutil.ignore_patterns(
            "__pycache__", "*.pyc", "*.pyo", ".DS_Store", "Thumbs.db"
        ))
        (temp / "INSTALL.txt").write_text(
            "CARTOON SHORT KIT 3D - COMPLEMENTO\n\n"
            "Para agregar el modo 3D al Skill español ya instalado, extrae la carpeta "
            "kit/ de este ZIP dentro de la carpeta principal del Skill, al mismo nivel "
            "que SKILL.md. La estructura final debe ser: SKILL.md y kit/.\n\n"
            "El modo 2D independiente no requiere este complemento.\n",
            encoding="utf-8",
        )
        output = DIST / "Cartoon-Short-Kit-3D-Addon.zip"
        zip_tree(temp, output)
    return output


def validate_zip(path: Path, expected_skill_folder: str | None, require_kit: bool) -> None:
    with zipfile.ZipFile(path) as zf:
        names = set(zf.namelist())
        if any("__pycache__" in n or n.endswith((".pyc", ".pyo")) for n in names):
            raise SystemExit(f"El paquete contiene cachés de Python: {path.name}")
        if expected_skill_folder:
            skill_entry = f"{expected_skill_folder}/SKILL.md"
            if skill_entry not in names:
                raise SystemExit(f"Falta {skill_entry} en {path.name}")
            if require_kit and f"{expected_skill_folder}/kit/tools/setup.sh" not in names:
                raise SystemExit(f"Falta el instalador 3D en {path.name}")
            if not require_kit and any(n.startswith(f"{expected_skill_folder}/kit/") for n in names):
                raise SystemExit(f"El paquete 2D no debe incluir kit/: {path.name}")
        elif require_kit and "kit/tools/setup.sh" not in names:
            raise SystemExit(f"Falta kit/tools/setup.sh en {path.name}")


def main() -> None:
    validate_skill_file(EN_SKILL, "cartoon-audio-short-en")
    validate_skill_file(ES_SKILL, "cartoon-audio-short-es")

    required_kit_files = [
        KIT / "engine" / "index.html",
        KIT / "tools" / "setup.sh",
        KIT / "tools" / "render.mjs",
        KIT / "tools" / "finish.sh",
        KIT / "example" / "soldier" / "audio.py",
        KIT / "vendor" / "three.module.js",
        KIT / "vendor" / "toon.ts",
    ]
    missing = [str(p.relative_to(ROOT)) for p in required_kit_files if not p.is_file()]
    if missing:
        raise SystemExit("El kit 3D está incompleto. Faltan:\n- " + "\n- ".join(missing))

    DIST.mkdir(exist_ok=True)
    outputs = [
        package_skill(
            "cartoon-audio-short-es", ES_SKILL, False,
            "Cartoon-Audio-Short-ES-2D.zip",
        ),
        package_skill(
            "cartoon-audio-short-es", ES_SKILL, True,
            "Cartoon-Audio-Short-ES-3D.zip",
        ),
        package_skill(
            "cartoon-audio-short-en", EN_SKILL, True,
            "Cartoon-Audio-Short-EN-3D.zip",
        ),
        build_addon(),
    ]

    validate_zip(outputs[0], "cartoon-audio-short-es", require_kit=False)
    validate_zip(outputs[1], "cartoon-audio-short-es", require_kit=True)
    validate_zip(outputs[2], "cartoon-audio-short-en", require_kit=True)
    validate_zip(outputs[3], None, require_kit=True)

    print("Paquetes creados y estructura validada:")
    for output in outputs:
        print(f"- {output.name} ({output.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
