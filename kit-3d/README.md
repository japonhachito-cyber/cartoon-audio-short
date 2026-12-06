# Cartoon Short Kit 3D

Complemento de renderizado para crear personajes 2D dentro de escenarios 3D con Three.js y Chromium sin cabeza. Este kit no es necesario para el modo 2D independiente del Skill en español.

## Contenido

- `engine/`: renderizador, mundo, materiales, personajes, pintura y movimiento.
- `example/soldier/`: ejemplo funcional de historia, audio y hoja de fotogramas.
- `tools/`: preparación de proyecto, sincronización, render de fotogramas, hojas de contacto y finalización MP4.
- `vendor/three.module.js`: Three.js r160.
- `vendor/toon.ts`: biblioteca Pen/cabeza/rostro de `mromidev/claude-animated-shorts`.
- `vendor/licenses/`: avisos MIT de las dependencias vendorizadas.

## Preparar un proyecto

Desde la carpeta `kit-3d`, ejecuta:

```bash
bash tools/setup.sh ~/shorts/my-short
```

El script copia los archivos del kit al proyecto, copia Three.js localmente, transforma `toon.ts` en JavaScript usando `module.stripTypeScriptTypes` y copia `finish.sh` a la raíz del proyecto. No descarga Three.js ni `toon.ts`.

## Requisitos

- Node.js 22.6 o posterior.
- Python 3, `numpy` y `Pillow`.
- FFmpeg (`ffmpeg` y `ffprobe`).
- Playwright y Chromium. Si hace falta: `npm install --global playwright && npx playwright install chromium`.
- Bash. En Windows, usar WSL o Git Bash.

El script de instalación prepara el proyecto, pero no instala FFmpeg, Python ni Chromium. Comprueba esos requisitos antes de renderizar.

## Audio del ejemplo

`example/soldier/audio.py` lee `voice.mp3` y genera directamente `mix_raw.wav`. No hay un `mix.py` separado en esta distribución. `tools/finish.sh` normaliza, codifica y ejecuta QA.

## Atribución

Este paquete incluye dependencias de terceros bajo MIT. Consulta `vendor/licenses/` y `../THIRD_PARTY_NOTICES.md`. Conserva esos avisos cuando redistribuyas el kit.
