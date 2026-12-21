# Práctica 01: subtítulo cinético con palabra clave resaltada

- **Técnica:** subtítulo palabra por palabra + palabra clave en serif itálica dentro de una caja (fichas 05 y 06).
- **Motor:** HyperFrames 0.10.58 + GSAP 3.15 (instalado por npm porque jsDelivr está bloqueado en el entorno).
- **Resultado:** 1080×1920, 30 fps, 6 s, 184 KB, renderizado en 9 s. Ver `fotogramas.png`. **Nivel A.**
- **Contraste:** texto 16,1:1, palabra clave 10,8:1 (AAA).
- **Correcciones respecto del video:** ninguna funcional. La paleta es propia, no copiada.

Reproducir:
```bash
npm i gsap@3.15.0 && npx --yes hyperframes@0.10.58 render
```
