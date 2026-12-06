# Cartoon Audio Short — Skills ES/EN + Kit 3D opcional

Repositorio para distribuir dos versiones lingüísticas del Skill y un complemento de renderizado 3D. El idioma y la tecnología se eligen según el paquete que instale cada usuario.

## Qué hace cada versión

| Paquete | Idioma | Funcionamiento |
|---|---|---|
| Skill ES 2D | Español | Puede crear videos completamente 2D con las herramientas nativas disponibles en Claude. No requiere instalar el kit 3D. |
| Skill ES 3D | Español | Incluye el flujo de personajes 2D dentro de escenarios 3D y el kit de renderizado. También conserva la posibilidad de solicitar un video 2D plano. |
| Skill EN 3D | Inglés | Utiliza inglés por defecto y se distribuye con el kit para el flujo de personajes 2D dentro de un mundo 3D. |
| Kit 3D Add-on | — | Añade el motor 3D a una instalación existente del Skill en español. |

**Importante:** en la versión española, el kit es opcional. Sin la carpeta `kit/`, el Skill debe trabajar en el modo 2D independiente. Con `kit/` instalado, puede utilizar el flujo 3D cuando el usuario lo solicite.

## Estructura del repositorio

```text
cartoon-audio-short/
├── README.md
├── README.en.md
├── THIRD_PARTY_NOTICES.md
├── LICENSE-STATUS.md
├── skills/
│   ├── cartoon-audio-short-en/
│   │   ├── SKILL.md
│   │   └── README.md
│   └── cartoon-audio-short-es/
│       ├── SKILL.md
│       └── README.md
├── kit-3d/
│   ├── engine/
│   ├── example/
│   ├── tools/
│   └── vendor/
└── scripts/
    └── build_packages.py
```

## Crear los paquetes descargables

Requiere Python 3.9 o posterior. Desde la raíz del repositorio ejecuta:

```bash
python scripts/build_packages.py
```

El script genera cuatro ZIP en `dist/` y comprueba sus rutas principales:

1. `Cartoon-Audio-Short-ES-2D.zip` — Skill español independiente, sin `kit/`.
2. `Cartoon-Audio-Short-ES-3D.zip` — Skill español con `kit/` incluido.
3. `Cartoon-Audio-Short-EN-3D.zip` — Skill inglés con `kit/` incluido.
4. `Cartoon-Short-Kit-3D-Addon.zip` — solo `kit/`, para añadir 3D a una instalación española existente.

Cada ZIP instalable incluye una carpeta de Skill con un archivo `SKILL.md` en su raíz. Los dos documentos fuente del repositorio también se llaman `SKILL.md` y sus nombres internos (`name`) coinciden con el nombre de sus carpetas.

## Instalación

### Español 2D independiente

Descarga y extrae `Cartoon-Audio-Short-ES-2D.zip`. Instala la carpeta `cartoon-audio-short-es` como Skill en Claude. No agregues `kit/` si solo deseas el flujo 2D.

### Español con 3D

Puedes instalar `Cartoon-Audio-Short-ES-3D.zip`, que ya incluye `kit/`, o instalar primero el paquete ES 2D y después extraer la carpeta `kit/` de `Cartoon-Short-Kit-3D-Addon.zip` dentro de la carpeta `cartoon-audio-short-es`, al mismo nivel que `SKILL.md`.

### Inglés 3D

Descarga `Cartoon-Audio-Short-EN-3D.zip` e instala la carpeta `cartoon-audio-short-en` como Skill. El paquete incluye `kit/` junto a `SKILL.md`.

## Requisitos del modo 3D

- Node.js 22.6 o posterior.
- Python 3 con `numpy` y `Pillow`.
- FFmpeg (`ffmpeg` y `ffprobe`).
- Playwright y Chromium. Si faltan: `npm install --global playwright` y `npx playwright install chromium`.
- Bash. En Windows, utiliza WSL o Git Bash.

El instalador del kit prepara el proyecto y utiliza las bibliotecas incluidas en `kit/vendor/`. No descarga Three.js ni `toon.ts`. El instalador no instala FFmpeg, Python o Chromium por sí solo.

## Audio del ejemplo

`example/soldier/audio.py` genera directamente `mix_raw.wav` a partir de `voice.mp3`, música y SFX. No hay un archivo `mix.py` separado. `tools/finish.sh` normaliza y codifica el MP4 y ejecuta controles de calidad.

## Dependencias y licencias

El kit contiene dependencias de terceros bajo MIT: Three.js r160 y la biblioteca `toon.ts` de `mromidev/claude-animated-shorts`. Conserva los avisos de licencia de `kit-3d/vendor/licenses/` y consulta `THIRD_PARTY_NOTICES.md`.

No se ha añadido una licencia general para el contenido original del repositorio. Consulta `LICENSE-STATUS.md` antes de redistribuirlo o aceptar contribuciones.
