# Práctica 04 — Primer video UTE AMBIENTE: "Puntos verdes: de 41 a 21"

Reel vertical de 27,5 s (1080×1920, 24 fps) sobre la reducción de puntos verdes en CABA. Aplica de punta a punta el `PLAYBOOK.md`: dato verificado → sistema visual de UTE AMBIENTE → voz primero → animación atada a cada palabra → música en el beat → mezcla → autorrevisión.

**Estado: borrador para revisión del usuario. No publicar sin su aprobación.**

## Fuente (nivel B: fuente primaria leída completa)
Auditoría General de la Ciudad de Buenos Aires, **Informe Ejecutivo 12.25.02 "Reciclado Urbano"** (IF-2026-00020015-AGCBA-DTACO). Emitido el 26/08/2026 y firmado el 02/09/2026. Auditoría de desempeño sobre la DGRECI, período 2024.
URL: https://www.agcba.gov.ar/docs/inf-res20260902_2605--RECICLADO-URBANO.-Resol.-136.pdf

| En pantalla | En el informe |
|---|---|
| 41 → 21 puntos verdes | Obs. 6: "se redujo de 41 en el año 2023 a 21 en 2024 … disminución aproximada del 48,8 %" |
| Comunas 12 y 14: −67 %; 13: −60 %; Ciudad: −49 % | Obs. 6: "comunas 12 y 14, con reducciones del 66,7 %, y la comuna 13, con una reducción del 60 %" |
| "2 de cada 3" | 66,7 % = dos tercios (redondeo propio) |
| 33 %: 55.796 t de una meta de 166.482 t | Obs. 1: "meta programada fue de 166.482 toneladas, mientras que la ejecución alcanzó 55.796 toneladas (33 % de cumplimiento)" |
| Descargo: incendio de Barracas | Conclusiones: "el auditado atribuye parte de este desvío al incendio … sus causas exceden dicho evento puntual" |

Matices:
- El organismo auditado discrepa en notas al pie con las observaciones 5 y 9. No discute la 6 (puntos verdes) ni la cifra de la meta.
- El cierre ("defender los puntos verdes es defender el trabajo de recuperadores urbanos y cooperativas") es **postura editorial** de UTE AMBIENTE, no un dato del informe. Que el sistema de Centros Verdes lo operan cooperativas de recuperadores consta en páginas oficiales del GCBA (vistas en búsqueda, no leídas completas: nivel C).
- **No se usaron** las cifras del carrusel (reel de @agustinagrasso): "más de 6.000 familias" y los dichos de Jorge Macri siguen sin verificar.

## Sistema visual
El carrusel 4:5 de UTE AMBIENTE (`UTE_AMBIENTE_sistema_carrusel_4x5.md`) llevado a 9:16:
- Fondo negro.
- Títulos en Red Hat Display Black, en mayúsculas y alineados a la derecha. Cuerpo en Poppins 500/700. Fuentes de `@fontsource`.
- Verde Hoja para lo que se pierde o se defiende y Azul Cielo para el reparto territorial y los trabajadores. Arena y Verde Bosque en el pie.
- Papel rasgado generado como SVG dentado. 5 puntos de paginación como en el carrusel. Logo "logo sello" de Drive, recortado, siempre sobre Arena (sus letras son oscuras).

Contraste medido (WCAG): blanco/negro 21; Verde Hoja/negro 7,47; Azul Cielo/negro 8,02; negro/verde al 82 % 5,2; Bosque/Arena 7,25; gris #bfbebb/negro 11,3.

Zona segura: el texto clave va entre y≈150 y y≈1200, y nada importante en el cuarto inferior ni en la franja derecha baja (íconos de Reels).

## Guion y tiempos (voz → plano)
| Plano | Inicio | Voz | Evento atado a la palabra |
|---|---|---|---|
| 01 Gancho | 0 | "En solo un año, la Ciudad eliminó casi la mitad de sus puntos verdes." | "la mitad" @2,52 en verde |
| 02 41→21 | 4,5 | "Lo verificó la Auditoría porteña: de cuarenta y uno en 2023, a veintiuno en 2024." | 41 puntos @6,80; 20 se apagan y aparece 21 @8,76 |
| 03 Comunas | 11 | "Y no fue parejo: en las comunas doce y catorce, cerraron dos de cada tres." | barras @12,92 / 13,30 / 13,56; 2 de 3 se apagan @14,26 |
| 04 Meta | 15,5 | "Ese año, el programa de reciclado de la Ciudad cumplió apenas un tercio de su meta." | barra 33,5 % desde "cumplió" @17,94; "33 %" @19,00 |
| 05 Cierre | 20,5 | "Defender los puntos verdes es defender el trabajo de recuperadores urbanos y cooperativas. Y nuestro ambiente." | línea por palabra; pie Arena con logo @24,9–26,2 |

## Audio
- Voz: Piper `es_AR-daniela-high`. Los datos de la voz son CC BY-SA 4.0: dar crédito en la publicación.
- Dos líneas se rehicieron por inteligibilidad, comprobada transcribiendo cada línea sola con faster-whisper:
  - "cerró casi" se transcribía "se evoca así" → se cambió a "eliminó".
  - "doce y catorce" duraba 0,5 s y salía "2014" → esa línea va con `--length-scale 1.12`.
- Whisper transcribe "porteña" como "Portela": hay que confirmarlo de oído.
- Música sintetizada (`musica.py`): 120 BPM, golpe en cada corte (0 / 4,5 / 11 / 15,5 / 20,5 s) y un beat de silencio antes del cierre. El colchón pasa de re menor a fa mayor en el cierre: de la denuncia a la propuesta.
- Ducking igual al de la práctica 03. Normalización en dos pasadas.
- **Medido en el MP4 final: −14,0 LUFS, pico −1,9 dBFS, LRA 3,4 LU.** Con TP −1,5 el AAC subió el pico a −1,1 dBFS, por eso el objetivo quedó en −2,0.

## Verificación
- `hyperframes lint`: 0 errores y 6 avisos (estructura anidada, ya aceptada en las prácticas 02 y 03).
- Render en 43 s. `ffprobe`: h264 1080×1920 24 fps, AAC 48 kHz, 27,5 s, 2,4 MB.
- Fotogramas revisados (`fotogramas.png`). Se corrigieron dos cosas:
  - El bloque verde tapaba el borde rasgado.
  - El texto superior de las placas 3 y 4 chocaba con los puntos de paginación.

## Reproducir
```bash
npm i && npm run render && bash mezclar.sh   # deja final.mp4; intermedios en build/
```

## Pendiente de decisión del usuario
- ~~Voz: sintética o humana.~~ **Decidido por el usuario (2026-12-21): se mantiene la voz sintética.** El crédito de la voz va en el texto de la publicación (ver `publicacion.md`).
- Fotos reales de puntos verdes o de cooperativas para el plano 01, si se consiguen por Drive.
- Texto de la publicación: borrador en `publicacion.md`, a revisar.
