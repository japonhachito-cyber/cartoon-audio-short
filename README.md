# Cartoon Audio Short — Skills ES/EN + Kit 3D opcional

Repositorio para distribuir dos versiones lingüísticas del Skill y el complemento de renderizado 3D. La arquitectura está preparada para que el usuario elija qué instalar.

## Qué hace cada versión

| Paquete | Idioma | Sin kit 3D | Con kit 3D |
|---|---|---|---|
| Skill ES | Español | Video 2D independiente mediante las herramientas nativas disponibles en Claude | Puede activar el flujo de personajes 2D dentro de un mundo 3D |
| Skill EN | Inglés | No es el flujo previsto para esta distribución | Usa el motor 3D y el kit incluido |

**Importante:** el Skill en español no necesita el kit para funcionar en 2D. El kit es un complemento opcional para añadir el flujo 3D. El Skill en inglés usa inglés por defecto y se distribuye junto con el kit porque sus instrucciones describen ese flujo 3D.

## Estructura del repositorio

```text
cartoon-audio-short-github/
├── README.md
├── THIRD_PARTY_NOTICES.md
├── LICENSE-STATUS.md
├── skills/
│   ├── cartoon-audio-short-en/
│   │   └── SKILL.md
│   └── cartoon-audio-short-es/
│       └── Cartoon_audio_short.md
├── kit-3d/
│   ├── engine/
│   ├── example/
│   ├── tools/
│   └── vendor/
└── scripts/
    └── build_packages.py
```

## Paquetes descargables

El script de empaquetado genera cuatro ZIP independientes en `dist/`:

1. `Cartoon-Audio-Short-ES-2D.zip` — Skill en español; no incluye el kit.
2. `Cartoon-Audio-Short-ES-3D.zip` — Skill en español más el kit opcional 3D.
3. `Cartoon-Audio-Short-EN-3D.zip` — Skill en inglés más el kit 3D.
4. `Cartoon-Short-Kit-3D-Addon.zip` — solo el kit; se extrae dentro de la carpeta del Skill español para añadirle el modo 3D.

Para generar los paquetes:

```bash
python scripts/build_packages.py
```

Los ZIP se crean en `dist/`. Los paquetes de Skill llevan una carpeta raíz con su `SKILL.md`, como requiere la estructura del Skill. En el repositorio, el documento fuente español conserva el nombre original `Cartoon_audio_short.md`; al empaquetar se copia como `SKILL.md` para que sea instalable.

## Instalación recomendada

### Solo español 2D

Instala `Cartoon-Audio-Short-ES-2D.zip`. No instales ni copies `kit-3d/`. El Skill debe continuar trabajando en 2D sin requerir Three.js.

### Español con opción 3D

Instala `Cartoon-Audio-Short-ES-2D.zip` y agrega después el contenido de `Cartoon-Short-Kit-3D-Addon.zip` dentro de la carpeta instalada del Skill, de forma que quede `.../cartoon-audio-short-es/kit/tools/setup.sh`. También puedes instalar directamente `Cartoon-Audio-Short-ES-3D.zip`, que ya incluye ambos.

### Inglés 3D

Instala `Cartoon-Audio-Short-EN-3D.zip`. Incluye el kit en `kit/`, al mismo nivel que `SKILL.md`.

## Requisitos del modo 3D

- Node.js 22.6 o posterior.
- Python 3 con `numpy` y `Pillow`.
- FFmpeg (`ffmpeg` y `ffprobe`).
- Playwright y Chromium. Si no están instalados: `npm install --global playwright` y `npx playwright install chromium`.
- Bash. En Windows, usa WSL o Git Bash.

El instalador del kit prepara la carpeta del proyecto y usa las bibliotecas incluidas en `kit/vendor/`. No necesita descargar Three.js ni `toon.ts`. No instala por sí solo FFmpeg, Python o Chromium.

## Nota técnica sobre el audio

En la distribución recibida, `example/soldier/audio.py` genera directamente `mix_raw.wav` a partir de `voice.mp3`, música y SFX. No existe un `mix.py` separado. `finish.sh` normaliza, codifica el MP4 y genera la hoja de QA. Los dos documentos de Skill se ajustaron para reflejar los archivos que sí están presentes.

## Dependencias y licencias

El kit incluye dos dependencias vendorizadas bajo MIT: Three.js r160 y la biblioteca `toon.ts` de `mromidev/claude-animated-shorts`. Se conservaron los avisos de licencia en `kit-3d/vendor/licenses/`. Consulta `THIRD_PARTY_NOTICES.md`.

No se añadió una licencia general al repositorio porque todavía no se ha elegido qué licencia tendrá el contenido original y personalizado. Consulta `LICENSE-STATUS.md` antes de publicar o aceptar contribuciones.
