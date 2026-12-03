# Proceso de producción de Reels — BRÚJULA

## Stack técnico

| Herramienta | Uso | Notas |
|---|---|---|
| HTML + CSS + JS | Animación de escenas | 1080×1920 px, `overflow: hidden` |
| Playwright (Node.js CommonJS) | Grabación de pantalla | `require('/opt/node-tools/node_modules/playwright')`, ejecutable en `/opt/pw-browsers/chromium` |
| ffmpeg | Conversión WebM → MP4 | `libx264 crf 18 yuv420p faststart` |
| edge-tts | TTS (bloqueado en remoto) | Requiere `speech.platform.bing.com`; usar CapCut o ElevenLabs en su lugar |

---

## Flujo de trabajo

### 1. Brief mínimo necesario
- Título y autor/a de la nota
- Imágenes (idealmente sin fondo, PNG/WebP SRGBA)
- Duración objetivo (referencia: 38–45 s)
- Si hay voz en off: quién la graba o qué herramienta se usa

### 2. Concepto y guión
- Definir 4–5 escenas con mensaje claro por escena
- Escribir el guión de voz sincronizado al timeline
- Jerarquía de lectura: gancho → quién/qué → tensión → pregunta → cierre con marca

### 3. Producción HTML

**Estructura de archivos**
```
gordon_reel/
├── reel.html          # animación principal
├── record.cjs         # script Node.js de grabación
├── video/             # webm intermedios (descartables)
└── gordon_brujula.mp4 # output final
```

**Boilerplate del HTML**
- `body`: 1080×1920 px, `background: #000`, `overflow: hidden`
- Fuente: Montserrat vía Google Fonts (`wght@400;600;700;800;900`)
- Borde perimetral: `#border` fijo, 18px solid `#7DD0E2`, `z-index: 999`
- Cada escena: `position: absolute; inset: 0; opacity: 0`

**Imágenes**
- Si tienen transparencia (SRGBA): funcionan limpiamente sobre fondo negro sin blending extra
- Siempre `object-fit: cover`, `position: absolute; inset: 0; width: 100%; height: 100%`
- Brightness recomendada: `filter: brightness(1.4–1.5)` para fotos oscuras; archivales: `grayscale(1) contrast(1.1) brightness(0.78)`
- Siempre sumar gradiente de texto encima (ver patrones abajo)

**Gradientes de legibilidad**
```css
/* texto en zona superior: oscurecer de arriba hacia abajo */
background: linear-gradient(to bottom, rgba(0,0,0,0.88) 40%, transparent);

/* texto en zona inferior: oscurecer de abajo hacia arriba */
background: linear-gradient(to top, rgba(0,0,0,0.95) 40%, transparent);

/* texto a la izquierda, imagen a la derecha */
background: linear-gradient(to right, rgba(0,0,0,0.9) 0%, rgba(0,0,0,0.65) 50%, transparent 100%);
```

**Animaciones disponibles (keyframes)**
```css
@keyframes kb-zoom-in    /* Ken Burns: zoom lento hacia adentro */
@keyframes kb-zoom-out   /* Ken Burns: zoom lento hacia afuera */
@keyframes kb-pan-right  /* Ken Burns: paneo hacia la derecha */
@keyframes kb-pan-left   /* Ken Burns: paneo hacia la izquierda */
@keyframes drift-up      /* flotación suave (logos, íconos) */
@keyframes flicker       /* parpadeo de neón (títulos de impacto) */
@keyframes scan-line     /* línea de escaneo que cruza la pantalla */
@keyframes pulse-celeste /* pulso de brillo celeste (URL, CTA) */
```

**Helper JS**
```javascript
const PRE = 800; // ms de preload antes del inicio real

function show(id, delay=0) { /* opacity: 1, transform: none */ }
function hideScene(id, delay) { /* fade out 0.9s */ }
function showScene(id, delay) { /* fade in 0.9s */ }
```

**Timeline de referencia (38 s)**
| Escena | Inicio real | Duración efectiva | Función |
|--------|-------------|-------------------|---------|
| S1 Gancho / cita | 0 s | 4 s | Engancha en frío |
| S2 Perfil / contexto | 4 s | 9 s | Quién era |
| S3 Tensión / actualidad | 13 s | 8 s | El conflicto |
| S4 Pregunta central | 21 s | 9 s | La duda que invita a leer |
| S5 Cierre de marca | 30 s | 8 s | Logo + CTA + URL |

Regla de timing: después del último elemento de texto en una escena, dar 2–3 s de respiro antes del fade out. No más.

### 4. Script de grabación (record.cjs)

```javascript
const { chromium } = require('/opt/node-tools/node_modules/playwright');
const { execSync } = require('child_process');
const { readdirSync, statSync } = require('fs');
const path = require('path');

const HTML = '/ruta/absoluta/reel.html';
const VIDEO_DIR = '/ruta/absoluta/video';
const OUTPUT = '/ruta/absoluta/output.mp4';

(async () => {
  const browser = await chromium.launch({
    executablePath: '/opt/pw-browsers/chromium',
    headless: true,
    args: ['--no-sandbox', '--disable-setuid-sandbox'],
  });
  const context = await browser.newContext({
    viewport: { width: 1080, height: 1920 },
    deviceScaleFactor: 1,
    recordVideo: { dir: VIDEO_DIR, size: { width: 1080, height: 1920 } },
  });
  const page = await context.newPage();
  await page.goto(`file://${HTML}`, { waitUntil: 'networkidle', timeout: 30000 });
  try { await page.waitForFunction(() => document.fonts.ready, { timeout: 15000 }); } catch (_) {}
  await page.waitForTimeout(DURACION_MS + 2000); // duración + 2s buffer
  await context.close();
  await browser.close();

  const webm = readdirSync(VIDEO_DIR)
    .filter(f => f.endsWith('.webm'))
    .map(f => path.join(VIDEO_DIR, f))
    .sort((a, b) => statSync(b).mtimeMs - statSync(a).mtimeMs)[0];

  execSync(`ffmpeg -y -i "${webm}" -c:v libx264 -preset slow -crf 18 -pix_fmt yuv420p -movflags +faststart "${OUTPUT}"`, { stdio: 'inherit' });
})();
```

> **Importante:** usar `.cjs` (CommonJS), no `.mjs`. La ruta a playwright debe ser explícita.

### 5. Verificación de frames

```bash
# Extraer frames en puntos clave para verificar antes de entregar
ffmpeg -ss 3 -i output.mp4 -frames:v 1 frame_s1.png 2>/dev/null   # S1 con texto
ffmpeg -ss 8 -i output.mp4 -frames:v 1 frame_s2.png 2>/dev/null   # S2 con imagen
ffmpeg -ss 15 -i output.mp4 -frames:v 1 frame_s3.png 2>/dev/null  # S3 serie
ffmpeg -ss 25 -i output.mp4 -frames:v 1 frame_s4.png 2>/dev/null  # S4 pregunta
ffmpeg -ss 34 -i output.mp4 -frames:v 1 frame_s5.png 2>/dev/null  # S5 cierre completo
```

---

## Paleta y tipografía (ver CLAUDE.md para la referencia completa)

| Elemento | Valor |
|---|---|
| Negro fondo | `#000000` |
| Blanco texto | `#FFFFFF` |
| Celeste marco/acento | `#7DD0E2` |
| Violeta firma/autor | `#CB6CE6` |
| Rojo aguja/acento | `#E84A3F` |
| Montserrat pesos | 600 / 700 / 800 / 900 |

---

## Voz en off

La red de la sesión remota bloquea servicios TTS externos (edge-tts requiere `speech.platform.bing.com`).

**Opciones recomendadas:**
1. **CapCut** — TTS nativo en español con voces masculinas/femeninas argentinas. Pegar el guión en "Texto a voz".
2. **ElevenLabs** (web) — calidad profesional; pegar el guión en la interfaz web.
3. **Grabación propia** — grabar con celular y mergear con `ffmpeg -i video.mp4 -i audio.m4a -c:v copy -c:a aac output_con_audio.mp4`.

**Mergear audio con ffmpeg (una vez que tenés el audio):**
```bash
ffmpeg -i gordon_brujula.mp4 -i voz.mp3 \
  -c:v copy -c:a aac -map 0:v:0 -map 1:a:0 \
  -shortest gordon_final.mp4
```

---

## Assets de marca reutilizables

| Asset | Ruta / ID | Uso |
|---|---|---|
| Logo "Brújula Informativa" (sello) | `images/4.png` (1080×1350 RGBA) | Cierre de reel, scene final |
| Actor Gordon con cigarrillo | `images/3.png` (1080×1350 SRGBA) | Perfil del personaje |
| Actores de la serie | `images/1.webp` (1080×1350 SRGBA) | Escena Netflix/actualidad |
| López Rega (archivo B&W) | `images/2.png` (1080×1350 SRGBA) | Escena histórica/archivo |
| Plantilla MAESTRO Canva | DAHWyuSMqs8 | Post 4:5 estático |
| Gradiente MAESTRO inferior | MAFvW5ALujQ | Elemento Canva reutilizable |

---

## Checklist de entrega

- [ ] Ortografía y tildes en todos los textos
- [ ] Contraste WCAG: texto blanco sobre oscuro (ok por defecto con degradés), violeta sobre negro (6.8:1 ok)
- [ ] Brillo de imágenes visible en pantalla de celular (brightness ≥ 1.3–1.5 para fotos oscuras)
- [ ] Borde celeste aparece desde escena 2 en adelante (no en S1)
- [ ] Logo en cierre con sello secundario (no el logotipo principal a menos que se autorice)
- [ ] URL en cápsula celeste con texto negro
- [ ] Firma del autor en violeta
- [ ] Crédito fotográfico de cada imagen (declarar en entrega si falta)
- [ ] Duración: 35–45 s ideales para Instagram Reel
