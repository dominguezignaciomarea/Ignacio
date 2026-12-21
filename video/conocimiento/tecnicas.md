# Técnicas

Cada técnica con su fuente (ficha), su nivel de evidencia y cómo se hace acá.

## Subtítulos y texto en pantalla
| Técnica | Cómo | Fuente | Nivel |
|---|---|---|---|
| Subtítulo cinético palabra por palabra | Cada palabra aparece con *pop* (escala 0,85→1, `back.out`) cuando se dice | 05, 06, 07, 08 | **A** (práctica 01) |
| Una palabra clave por frase | Resaltada en serif itálica dentro de una caja de color de acento | 05 | **A** |
| Sincronía con la voz | Marcas de tiempo por palabra (WhisperX o faster-whisper `word_timestamps=True`) → tiempos de aparición | 06 | B |
| Texto que no tape la cara | Detección de cara con MediaPipe → zonas prohibidas para overlays | 06 | B |
| Tarjeta-sistema numerada | Tarjeta con título + "0X/0N" + subtítulo, siempre igual | 06, 01 | observado |

## Estructura y ritmo
| Técnica | Cómo | Fuente | Nivel |
|---|---|---|---|
| Gancho en el primer segundo | Promesa de jerarquía ("la primera skill"), pregunta ("¿qué pasa si…?") o dato curioso ("La vendió. Dos veces.") | 05, 07, 01 | observado |
| Lista numerada | Ítems de 1–6 s; lista visible con el ítem actual resaltado | 03, 07, 01 | observado |
| Un concepto por plano (~2 s) | Cortar por idea, no por tiempo | 05 | observado |
| Demo dentro del reel | Mostrar el comando y su resultado, no solo hablar | 05, 07 | observado |
| Mismo sujeto, estilo variable | Para comparar estilos aislando la variable | 03 | observado |

## Ritmo por tempo (práctica 02)
| Técnica | Cómo | Fuente | Nivel |
|---|---|---|---|
| Cortes en el beat | Tempo fijo (120 BPM): cada aparición en múltiplos de 0,5 s | STYLE.md Pictogram Motion | **A** |
| Texto que sube desde una máscara | Contenedor `overflow:hidden` + `yPercent 110→0`, `expo.out`; la segunda línea 0,08 s después | STYLE.md Pictogram Motion | **A** |
| HUD con progreso | Texto monoespaciado en las esquinas + N marcas (la actual alta, las vistas atenuadas) | STYLE.md Pictogram Motion | **A** |
| Dato como pictograma | 10 personas = 10 partes iguales; 10 círculos = 10 % de emisiones cada uno | práctica 02 | **A** |

## Formatos explicativos (reutilizables como skills propias)
"Qué pasa si" en 3D · minimalista con datos · monigotes de palitos · despiece isométrico con rótulos · mapa 3D con ruta animada · gráfico de barras que crece con datos reales (07). Pizarra, acuarela, papel recortado y más (03, 08).

## Audio
| Técnica | Cómo | Fuente | Nivel |
|---|---|---|---|
| *Ducking* | Bajar la música cuando hay voz: `ffmpeg … sidechaincompress` (≈ −10 dB) | 06 | **A** (práctica 03) |
| Limpieza de voz | DeepFilterNet | 06 | B |
| Normalización | `loudnorm` en dos pasadas a −14 LUFS / ≤ −1 dBTP (valor del STYLE.md de Pictogram Motion; el valor que pide Instagram sigue sin verificar en una fuente de Meta) | 06, STYLE.md | **A** (técnica); D (valor de Instagram) |
| Música en el beat | Acentos en cada corte, silencio antes del golpe final | STYLE.md | **A** (±1,1 ms) |
| Sincronía palabra → imagen | Marcas por palabra → tiempo de aparición de cada número | 06, 01 | **A** (práctica 03) |

## Control de calidad
| Técnica | Cómo | Fuente | Nivel |
|---|---|---|---|
| Autorrevisión por fotogramas | Extraer fotogramas del render y revisarlos antes de entregar | 01, 06 | **A** (se hizo en la práctica 01) |
| Prueba final de instalación | Correr una prueba mínima después de instalar el kit | 06 | B |
