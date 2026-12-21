# 05 — find-skills: "la primera skill que debes instalar"

- **Archivo Drive:** "💬 Comenta SKILLS y te mando el comando…" (`14zoLSZ35uamvwYUMfuMdYbcyh-Ul4wKT`)
- **Duración / formato:** 32,8 s · 720×1280 · vertical
- **Idioma:** español (España)
- **Cuenta en pantalla:** @modoexpertoia
- **Formato del reel:** tutorial corto + embudo "comentá SKILLS"

## Qué promete
Que `find-skills` (de Vercel) elige e instala sola la mejor skill para cada video. **C**: el mecanismo es real (B), pero que elija "la mejor" no está demostrado.

## Transcripción clave
- 00:00 "Si haces vídeos con Claude, esta es la primera skill que debes instalar… Se llama Find Skills, es de Vercel, 4,6 millones de instalaciones."
- 00:11 "Rastrea un millón y medio de skills, mira instalaciones y estrellas, ve que HyperFrames lleva un millón 700 mil, la instala y te hace el reel."
- 00:23 "Es gratis, código abierto. Comenta skills…"

## Lo que se ve en pantalla
- Tarjeta del repo `vercel-labs/skills`: "The open agent skills tool · npx skills", MIT, "nº 1 de 1.569.665 skills" en skills.sh.
- Terminal simulada: `> hazme un reel animado para Instagram` → `find-skills buscando en skills.sh` → `$ npx skills find animated video` → ranking: animated-video (134), viral-video-animated-captions (252), animated-explainer-video (134), **hyperframes (1,7 M)**, style-sampling (278,9 mil), seedance (15,3 mil) → `$ npx skills add heygen-com/hyperframes@hyperframes`.
- Mensaje privado final (literal): `$ npx skills add vercel-labs/skills --skill find-skills` + "mis 5 skills de video": **hyperframes, hyperframes-registry, media-use, remotion-best-practices, gsap-core**.
- Ejemplo final: "EJEMPLO · HECHO CON HYPERFRAMES" (tarjetas de producto, café).

## Técnicas enseñadas
| Técnica | Explicación | Evidencia | Transferible / coyuntural |
|---|---|---|---|
| Descubrir skills por popularidad | `npx skills find <consulta>` busca en el registro skills.sh | B (README de vercel-labs/skills) | coyuntural |
| Popularidad ≠ calidad | El video ordena por instalaciones; eso mide adopción, no adecuación | crítica propia | transferible |

## Herramientas y skills mencionadas
| Nombre | Fuente primaria | Costo / licencia | Evidencia |
|---|---|---|---|
| find-skills / `npx skills` | github.com/vercel-labs/skills (44,5 k ★) | gratis, MIT | B |
| HyperFrames | github.com/heygen-com/hyperframes (111 k ★) | gratis, Apache 2.0 | **A** (render probado, ver práctica 01) |
| remotion-best-practices | skills de github.com/remotion-dev/skills | Remotion tiene licencia propia (ver herramientas.md) | B |
| gsap-core | GSAP (usado por HyperFrames) | gratis | B |
| hyperframes-registry, media-use | parte del ecosistema HyperFrames | Apache 2.0 | C (no verificado individualmente) |
| Cifras 4,6 M / 1,7 M instalaciones | skills.sh | — | C (skills.sh no accesible desde este entorno) |

## Análisis del propio video como pieza
- **Gancho:** "Si haces vídeos con Claude, esta es la primera skill…" + corona/#1 animada. Promesa de jerarquía.
- **Estructura y ritmo:** una palabra o dos por pantalla (subtítulo cinético arriba), un concepto por plano de ~2 s.
- **Tipografía y color:** sans blanca sobre fondo casi negro; **palabra clave en serif itálica dentro de una caja dorada** ("primera", "mejor", "find-skills", "millones", "HyperFrames"). Alterna fondos oscuros y crema para separar bloques.
- **Recursos:** contador animado (1,9 M → 4,6 M), terminal ficticia tipeando, ranking con barras, CTA con simulación del comentario y del mensaje privado.
- **Audio:** voz en off, sin cara en cámara.
- **Accesibilidad:** subtítulos integrados (sí); el texto de la terminal es chico para celular.

## Lo que no muestra / críticas
- Es contenido de captación: el comando completo está en pantalla, así que el "comentá" no es necesario.
- La "elección inteligente" es un ranking por instalaciones. Instalar automáticamente skills de terceros implica correr código ajeno: hay que revisarlas.
- No muestra el reel resultante en detalle ni cuánto tardó o costó.

## Práctica realizada
`video/practicas/01_subtitulo_palabra_clave_hyperframes/`: se reprodujo el **subtítulo cinético con palabra clave en caja** con HyperFrames. Render 1080×1920, 30 fps, 6 s, en 9 s. **Nivel A.**

## Para aplicar en nuestros videos
1. Subtítulo palabra por palabra con una sola palabra clave resaltada por frase.
2. Usar HyperFrames como motor principal (Apache 2.0, sin restricciones por tamaño de organización).
3. Antes de instalar una skill sugerida por popularidad, leer su SKILL.md y su licencia.
