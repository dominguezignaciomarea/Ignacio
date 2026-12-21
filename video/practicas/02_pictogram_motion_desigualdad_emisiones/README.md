# Práctica 02: dato de justicia climática en estilo "Pictogram Motion"

- **Técnicas:** seguir un `STYLE.md` de Lemo-Opuscar (ficha 08) con un motor propio (HyperFrames + GSAP). Grilla de discos en cinco tonos de un solo color con filas que se deslizan, pictogramas hechos con discos y barras de extremo redondo, título de peso 900 que sube desde una máscara, HUD en monoespaciada con barra de progreso de N marcas, cortes cada 0,5 s (120 BPM).
- **Dato:** el 10 % más rico de la población mundial genera cerca del 50 % de las emisiones de CO₂ por consumo; la mitad más pobre, cerca del 10 %. Viene de la Clase 2 del usuario (`CLASE_2_transicion_energetica.md`, línea 96) y se atribuye a Oxfam, *Extreme Carbon Inequality* (2015). Después se verificó en la fuente primaria, con matices (consumo individual, datos 2007): ver la práctica 03, que corrige el texto en pantalla. En pantalla se usa "≈" porque son aproximaciones.
- **Resultado:** 1080×1920, 24 fps, 13 s, 1,1 MB, renderizado en 17 s. `hyperframes lint`: 0 errores, 12 advertencias de estructura (secciones con elementos anidados), que no afectan el render. **Nivel A.**
- **Contraste (WCAG):** texto crema sobre el patrón de apertura ≥ 8,6:1; acentos sobre fondo noche ≥ 10:1; texto oscuro sobre el patrón del cierre ≥ 5,0:1.
- **Tiempos de lectura:** cada número queda en pantalla ≥ 1,75 s; el cierre, 2,25 s (el STYLE.md pide ≥ 1,6 s).
- **Correcciones respecto de la primera versión:** el rótulo de la fuente se cortaba en dos líneas (se acortó); un tono del patrón del cierre daba 4,4:1 (se aclaró); un selector con *template literal* rompía el bundler de HyperFrames (se reemplazó por `getElementById`).
- **Sin audio:** el STYLE.md pide percusión sincronizada con los cortes. Queda pendiente (práctica de audio).
- **Licencias:** el STYLE.md es CC BY-NC 4.0 y se usó solo como guía. El código de esta práctica es propio. El video es del usuario.

Reproducir: `npm i && npm run render`.
