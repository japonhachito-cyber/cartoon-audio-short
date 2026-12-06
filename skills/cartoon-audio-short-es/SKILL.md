---
name: cartoon-audio-short-es
description: Haz un corto de dibujos animados en formato vertical. Ofrece 10 ideas, escribe el guion y luego convierte la locución del usuario en un MP4 terminado con música y efectos de sonido al 50 % del nivel de la voz. Úsalo para cualquier solicitud de corto animado o video de historia animada.
---

# Corto animado: idea → guion → locución → MP4 terminado

El Skill tiene dos modos. **Sin el kit 3D:** puede crear un video completamente 2D usando las herramientas nativas disponibles en Claude, sin instalar Three.js ni el motor adicional. **Con el kit 3D instalado:** crea personajes 2D estilo "cabeza de frijol" (tarjetas dibujadas en canvas con contornos color ciruela) dentro de un mundo 3D colorido con contornos de tinta negra, texturas pintadas, profundidad de campo y cámaras deslizantes. En ambos modos, la salida objetivo es de 1080x1920 y 30 fps, y dura exactamente lo mismo que la locución. La voz del usuario no se modifica. La música y los efectos de sonido (SFX) se generan y se mezclan debajo de la narración mediante el flujo de audio incluido.

## Reglas
- Las historias, personajes y tomas son siempre originales. Nunca recrees el video de otro creador toma por toma. Ofrece en su lugar una perspectiva original sobre la misma idea.
- Sin personas reales o vivas con nombre como personajes, ni mascotas o logotipos de marcas.
- Sin subtítulos a menos que el usuario lo pida. El texto diegético (un mensaje tallado, un letrero) está bien y debe leerse correctamente (no invertido/reflejado).
- Nunca edites ni cambies el tiempo de la voz. La imagen se sincroniza con ella, y cada reacción visual ocurre entre 0 y 3 fotogramas antes de su palabra correspondiente.
- **Niveles de audio:** mantén la narración clara y la música/SFX por debajo de la voz. Sigue la lógica de mezcla del `audio.py` incluido e inspecciona el resultado real; no afirmes una proporción RMS exacta del 50 % sin medirla. El ejemplo incluido usa un seguidor de envolvente para atenuar la música durante la narración, añade los SFX y genera `mix_raw.wav`. Este kit no contiene un `mix.py` independiente.
- Mantén informado al usuario con una lista de tareas. Envía una hoja de contactos con fotogramas fijos antes del renderizado largo.

## Etapa 1: Toma de datos (siempre primero)
Si ya hay un archivo de audio adjunto, pasa directamente a la Etapa 4. Si también se proporcionó un guion, úsalo para la sincronización temporal.
De lo contrario, haz una pregunta con AskUserQuestion (o texto plano si falta esa herramienta): **"¿Desde dónde estás empezando?"**
- **Locución lista**: pídeles que la suban, además del texto del guion si lo tienen (el guion hace que la sincronización sea exacta). Ve a la Etapa 4 cuando llegue.
- **Tengo un guion, necesito la locución**: ajusta el guion según la Etapa 3 si es necesario, devuélvelo con consejos de grabación, pide la carga y luego ve a la Etapa 4.
- **Necesito ideas de video y un guion**: ve a la Etapa 2.
También pregunta la duración objetivo si no la han dicho. El valor por defecto es de 20-30 s; se permiten de 45-60 s.

## Etapa 2: 10 ideas de video
Proporciona exactamente 10 ideas en una sola respuesta, numeradas, y pide al usuario que responda con un número (o "más"). Cada idea incluye:
- **Título** (5-8 palabras, impulsado por la curiosidad, p. ej. "El soldado que nunca se fue").
- **Línea de gancho**: la primera frase hablada, una paradoja planteada como un hecho ("Un hombre vendió la Torre Eiffel. Dos veces.").
- **El giro** en una línea (el desenlace irónico que finaliza el video).
- **Por qué se anima bien**: los 2-3 grandes momentos visuales (un colapso, una revelación, una persecución).
- **Real o leyenda**: di claramente si se trata de historia documentada, un relato disputado o folclore.

Qué hace que una idea sea "perfecta" para este formato:
- Una historia sorprendente con una causa y efecto físicos que se puedan mostrar.
- Un personaje común claro, riesgos que escalan y un giro en la última línea.
- Un entorno que se pueda construir a partir de formas 3D simples más tarjetas de dibujos animados (pueblos, puentes, barcos, castillos, desiertos, laboratorios, palacios).
- Mezcla las 10 a través de épocas y temas: antigua, medieval, siglo XIX, moderna, ciencia, animales, inventos, desastres, leyes extrañas, accidentes afortunados.
- Para cualquier cosa presentada como real, verifica los hechos clave con una búsqueda web antes de ofrecerla. No presentes una leyenda viral como un hecho. Si el usuario la quiere de todos modos, enmárcala como "dice la leyenda".
- Sin personas vivas reales como blanco de una broma, nada explícito y nada político.

## Etapa 3: Guion (después de que elijan)
Escribe solo la narración (sin acotaciones en el texto hablado), dimensionada a unas 3.7 palabras/s: 20 s ≈ 75 palabras, 30 s ≈ 110, 60 s ≈ 220. Fórmula:
1. **Gancho** (frase 1, sin preparación): el hecho absurdo.
2. **Ambientación** en 1-2 líneas: cuándo, dónde, quién, un detalle concreto.
3. **Escalación**, 2-4 tiempos, cada uno más grande. Otros dudan o se burlan. Usa un chiste de exageración.
4. **Misterio o pivote**: "Pero cuando..." / "Verás," introduce el mecanismo real, a menudo con una analogía cotidiana.
5. **Giro / desenlace**: corto, irónico y las últimas palabras del video.
Usa español hablado natural, salvo que el usuario solicite expresamente otro idioma. Mantén oraciones de alrededor de 8-15 palabras y números escritos como palabras. El guion, la narración, los diálogos y el texto en pantalla deben estar en el idioma solicitado. Nunca describas lo que el espectador ya está viendo.

Luego responde con:
- El guion en un bloque copiable, con el recuento de palabras y la duración estimada.
- Un plan visual de un párrafo (las tomas que animarás).
- Consejos de grabación: una voz de narrador constante y cálida; ElevenLabs funciona bien (una voz de narrador profunda, velocidad alrededor de 1.05-1.1, estabilidad alrededor del 45-55 %). Mp3 o wav está bien. Deja pausas naturales al final de las oraciones. Exporta sin música.
- La petición: **"Sube la locución cuando esté lista y haré el video completo."**
Conserva el texto del guion final. Dirige la sincronización en la Etapa 4, por lo que no se necesita reconocimiento de voz. Si grabaron una versión modificada, pide el texto final.

## Etapa 4: Construir el video (después de subir la locución)
Haz todo desde aquí sin detenerte. Pregunta solo si la sincronización no se puede resolver.

### 4.0 Elegir el modo de renderizado
Primero comprueba si existe una carpeta `kit/` junto a este `SKILL.md`. No busques en todo el sistema ni descargues archivos automáticamente.

**Modo 2D independiente (sin `kit/`):** si no existe `kit/`, este Skill sigue siendo utilizable. Crea el corto completamente en 2D con las herramientas nativas de Claude disponibles en el entorno. No intentes importar Three.js, `toon.ts` ni ejecutar `setup.sh`; no solicites instalar el kit para un trabajo 2D. Mantén los personajes, fondos, objetos, capas, movimientos y transiciones dentro de una composición 2D. Usa el renderizador o las herramientas de video disponibles. Si el entorno no puede producir un MP4 directamente, dilo con claridad y entrega los archivos/proyecto que sí puedas generar; nunca afirmes que el video se renderizó si no existe. En este modo, no ejecutes los comandos específicos del kit descritos en las secciones 4.1 a 4.8; realiza la animación, el audio y la exportación 2D con las capacidades nativas realmente disponibles en Claude.

**Modo 3D opcional (con `kit/`):** si `kit/` está presente y el usuario solicita el estilo de personajes 2D dentro de un mundo 3D, utiliza el motor incluido y sigue las secciones 4.1 a 4.8. Si el usuario pide expresamente un video 2D plano, respeta esa elección aunque el kit esté instalado y no ejecutes el motor 3D. Si pide 3D y el kit no está presente, explica que debe instalar el complemento 3D antes de ejecutar ese modo; no cambies silenciosamente a 2D.

Para el modo 3D, ejecuta `bash <skill>/kit/tools/setup.sh ~/shorts/<slug>`. El script copia el motor, el ejemplo, las herramientas y las bibliotecas vendorizadas al proyecto. El kit incluye Three.js r160 y la biblioteca `toon.ts` Pen de github.com/mromidev/claude-animated-shorts. Trata el kit fuente como de solo lectura.
- Requisitos del modo 3D: Node 22.6+, Python 3 con numpy + Pillow, ffmpeg y Playwright con Chromium (`npm i -g playwright && npx playwright install chromium` si falta).
- Las bibliotecas vendorizadas se incluyen en el paquete; no se necesita descargar Three.js ni `toon.ts`. Nunca deshabilites TLS ni eludas el proxy para instalar otras dependencias.
- Chromium: usa el navegador Playwright con `--use-angle=swiftshader --enable-unsafe-swiftshader --ignore-gpu-blocklist`. Eso proporciona WebGL por CPU; el tiempo de render depende del equipo y de la escena.

### 4.1 Sincronización
Ejecuta `python3 timing.py voice.mp3 script.txt --out work`.
- Con whisper o faster-whisper instalado, usa marcas de tiempo por palabra.
- De lo contrario, alinea frases del guion (divididas por puntuación) con segmentos de habla detectados por silencio, con una programación dinámica (DP) que hace coincidir sílabas con la duración y penaliza los finales de frase dentro de un segmento y las grandes pausas dentro de una frase.
- Sin ASR ni guion, pide el guion. Claude no puede escuchar audio.
- Revisa `work/phrases.json`: las pausas deben caer al final de las oraciones. Fotogramas totales = round(duración × 30).

### 4.2 Plan de tomas (`work/PLAN.md` antes del código)
Haz una fila por toma: fotogramas, palabras, ambientación, luz, movimiento de cámara, personajes/posturas/expresiones, efectos y señal de SFX.
- El fotograma 0 ya es la imagen del gancho.
- Usualmente una toma por frase. Fusiona frases diminutas en la siguiente toma.
- Ilustra cada oración literalmente. Los accesorios llevan los chistes.
- Varía los tamaños de toma: gancho en primer plano medio (MCU) → revelación amplia → toma doble → plano de detalle en el objeto clave → primer plano de reacción → movimiento de entorno para el desenlace.
- Usa la luz para los tiempos: día para lo normal, dorado para el declive o drama, azul nocturno para la explicación. Un salto en el tiempo obtiene un destello blanco de 6 fotogramas.
- La línea del giro recibe un impacto sonoro (la música se detiene, golpe bajo, acercamiento con balanceo). El desenlace físico de la última toma cae en la palabra final.

### 4.3 Mundo (`web/main.js`)
Conserva las secciones del motor: materiales toon, contrato de tinta, `add`/`tbox`, cielo, luces, tarjetas, objetivos de render/post, `applyLight`, `drawActors`, `swapForNd`, `renderFrame`. Reemplaza el mundo de ejemplo entre `// ---------- world ----------` y `// ---------- cards ----------`, además de las partes de la historia de `worldState()`.
- Construye a partir de primitivas con texturas de canvas pintadas (`paint.js`: tablas, vigas, madera podrida, piedra, musgo/hiedra, hierba, tierra, yeso, tejas, mármol, estandartes, texto tallado). Escribe nuevos pintores en el mismo estilo plano con costuras oscuras.
- Usa `tbox` para una densidad de texels constante, un gradiente toon de 2 pasos y niebla = color del horizonte.
- Fondo: colinas (esferas semienterradas), montañas (conos + cumbres nevadas), cipreses/pinos, casas lejanas, carteles de nubes pintadas.
- Los elementos de escenario (colapsos, caídas, puertas) son grupos pivotados impulsados por un progreso de 0..1 desde `worldAt(f)`, con partes suavizadas y escalonadas.
- El texto diegético curvo usa UVs planares. Comprueba que no esté invertido.

### 4.4 Elenco (`web/roman.js` → `web/toon.js`)
- `romanFront(p, outfitKey, opts)` dibuja en un canvas de diseño de 600x1000 con suelas en y=975. La tarjeta mide 2.25 m de alto, por lo que 1 unidad = 0.00225 m.
- Añade atuendos a `OUTFITS` (túnica/capa/armadura/casco/cabello/gorra/barba/delantal/vestido/toga) y nuevos tocados y accesorios en el mismo estilo.
- Posturas de brazos: colgar, lanza, apuntar, arriba, saludar, cadera, vientre, sien (+espiral), levantar, alcanzar (+levantar), mejilla, escudo, cruzar, pulgar.
- Expresiones: el conjunto FACE de toon.ts más ronquido, obstinado, entrecerrar ojos. Extiende FACE para más.
- Reconstruye tras editar con `cat web/toonbase.js web/roman.js > web/toon.js`. Renderiza una hoja de prueba de personajes antes de usar nuevos diseños.
- Los carteles (billboards) solo giran en guiñada (yaw), obtienen una sombra de contacto y una sombra con prueba alfa, y nunca reciben tinta en el pase del mundo.
- Construye claves de tarjeta a partir de valores redondeados con `q()` (para que el canvas se redibuje solo en cambios visibles).
- Una parte desprendida (p. ej. un casco levantado) es su propia tarjeta, alineada con `headCenter(seed)`: y = DECK + (partY − hc) × 0.00225.

### 4.5 Movimiento: fluido y vivo (`web/motion.js`)
- **Cámaras**: `camFromKeys(keys, f, {kicks})`. Usa desplazamientos smootherstep (18-45 f), `easeOut` para revelaciones y giros rápidos (whips), y puntos de paso `path` (Catmull-Rom) para movimientos curvos. Cada pausa se mueve ligeramente y nada se queda estático durante 4+ fotogramas. Usa balanceos de 3-5° en momentos dramáticos y sacudidas de rotación de 7 fotogramas en impactos.
- **Continuidad**: prefiere movimientos continuos (alejarse de un primer plano hacia una toma amplia, cambio de foco, grúa a través de la cubierta, acercamiento a un objeto). Corte limpio solo en saltos de lugar o tiempo, con un destello.
- **Los personajes nunca se congelan**: aplica `idle(f, seed)` a cada tarjeta, `blinkAt` para parpadeos y movimientos de cabeza en palabras acentuadas.
- **Acciones**: anticipación → sobrealcance `back` → asentamiento `spring`. Un pisotón es un descenso de 2 fotogramas + nube de polvo + sacudida. Las risas son una inclinación alternada + rebote.
- **Movimiento secundario**: la tela de los estandartes ondea, tarjetas de efectos de hojas/polvo/goteos/Zzz, agua fluyendo. Siempre hay algo en movimiento.
- **Caminatas**: `walk()` da la distancia + fase de paso. Pies plantados, rebote de 3-7 %.
- **Lente**: profundidad de campo (DOF) en primeros planos y planos medios (cInf 8-14 px), foco en los ojos. Las tomas amplias son nítidas. Los cambios de foco toman ~14 f.

### 4.6 Comprobación de aspecto (antes del render completo)
Renderiza fotogramas fijos a la mitad de cada toma más las transiciones y acciones clave: `node render.mjs stills/a "5,40,..."` luego `python3 sheet.py stills/a stills/sheet_a.jpg`. Mira la hoja y corrige estos fallos:
- **Encuadre vertical estrecho**: medio ancho horizontal = d·tan(hfov/2), con hfov = 2·atan(tan(vfov/2)·0.5625). A 4 m y fov 40 eso es ±0.8 m, así que distribuye a los personajes en profundidad.
- Barandillas o postes cruzando rostros (cámara dentro de la barandilla o a ~2.5 m de altura). La trayectoria de la cámara a través de casas, techos o arbustos. Objetos en primer plano a menos de ~2 m de distancia. El héroe oculto detrás de una columna.
- Texto invertido. Una tarjeta de parte desprendida desplazada hacia el lado equivocado.
- Grupos de materiales extruidos: 0 = tapas, 1 = lados+parte superior.
- Tinta faltante: depura la salida solo de bordes. Radio de tinta ~2.5 px a 1080. El cielo cuenta como profundidad lejana, no como tarjeta.
Envía la hoja al usuario con un resumen de una línea por toma, luego inicia el render completo.

### 4.7 Sonido (`audio.py` → `mix_raw.wav`)
Reescribe la tabla de señales (cues) en `audio.py` para la historia y conserva o adapta sus sintetizadores. El ejemplo incluido `audio.py` lee `voice.mp3`, sintetiza la música y los SFX, los mezcla con la voz y genera directamente `mix_raw.wav`. No crea pistas separadas y este kit no contiene un `mix.py`.
- Música: un bucle corto tipo marcha (bombo/caja, bajo punteado, colchón de metales). Se detiene en la línea del giro, luego continúa un zumbido bajo.
- SFX en eventos (en fotogramas/30): silbidos de aire (whooshes) en grandes movimientos, golpe seco en pisotones, estruendo+colapso en caídas, raspado en metal, campanilla en revelaciones, impacto sonoro en el giro, crujidos, chasquido, salpicadura, ronquido, hojas, ambiente de agua.
- Ejecuta `python3 audio.py` desde la carpeta del proyecto después de colocar allí `voice.mp3`. Escucha o inspecciona `mix_raw.wav`; no afirmes que la música o los SFX están exactamente al 50 % del RMS de la voz sin medir ese resultado.
- Bloquea la sincronización de imagen antes de generar el audio final. Si cambia el tiempo, actualiza las señales y vuelve a ejecutar `audio.py`.

### 4.8 Render + finalización
- Ejecuta `node render.mjs frames "0-<N-1>"` con Bash `run_in_background`, supervisado por un bucle Monitor que informa el progreso y detecta errores o la salida del proceso. `RESUME=1` continúa después de una interrupción. No ejecutes procesos pesados de Python al mismo tiempo en máquinas pequeñas.
- Ejecuta `bash finish.sh "Título"`. El instalador copia este archivo a la raíz del proyecto. Aplica normalización de sonoridad de FFmpeg a −14 LUFS / −1.5 dB de pico verdadero, codifica H.264 CRF 17 + AAC, realiza QA de congelamiento/negros y sonoridad, y escribe `out/qa_sheet.jpg`. Mira la hoja. Los tramos congelados ≥0.4 s o los fotogramas en negro necesitan corrección.
- Entrega el MP4 con SendUserFile y unas pocas líneas sobre lo que muestra cada toma. Ofrece subtítulos, ajustes o la siguiente idea de la lista.

## Trappas del motor (conservadas en el kit; manténlas si reconstruyes)
- `#include <fog_vertex>` / `<fog_fragment>` van en sus propias líneas.
- El pase final escribe `linearToOutputTexel(...)` (los objetivos de renderizado son HalfFloat lineales).
- El pase de normal+profundidad intercambia materiales por malla: mundo → normal/profundidad, tarjetas → máscara con prueba alfa (rgb 0, a = profundidad), manchas/nubes/cielo ocultos, agua → normal plana. La niebla y las sombras están apagadas durante este pase.
- La tinta va solo en el lado cercano de los saltos de profundidad. Los pliegues provienen del producto escalar de la normal. Los vecinos de tarjeta se omiten. La tinta se desvanece a ~140-520 m.
- DOF: 48 muestras con una prueba CoC por muestra (sin sangrado en primer plano).
- El sol proviene de az/el según el ajuste preestablecido de luz. La cámara de sombra se centra en la acción de cada toma.

## Arquitectura (referencia para editar el kit)
- `web/index.html` carga `main.js` (módulo ES) sobre un servidor HTTP local.
- `main.js`: renderizador, materiales toon, mundo, tarjetas (planos CanvasTexture de 1200x2000, origen en suelas), pases de color (muestras RT 4) → normal/profundidad → tinta+gradación (saturación, ganancia/elevación, viñeta, destello) → DOF a pantalla. Expone `window.renderFrame(f)` y `window.ready`.
- `story.js` exporta SHOTS, `shotAt`, `camAt`, `dofAt`, LIGHTS/`lightFor`, `worldAt`, `actorsAt(f, T)`, `fxAt(f, T)`. Todos son funciones puras del fotograma.
- `render.mjs`: Playwright → `renderFrame(f)` → `toDataURL('image/jpeg', .95)` → `frames/f0000.jpg`.
- `audio.py`: el ejemplo sintetiza y mezcla voz, música y SFX en `mix_raw.wav`. `finish.sh`: normalización de sonoridad con FFmpeg, codificación y QA.
- Personajes: la API Pen de mromidev/claude-animated-shorts `templates/bridge/toon.ts`, extendida en el mismo ámbito de módulo por el archivo del elenco.
