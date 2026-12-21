# Práctica 03: audio (voz, música en el beat, ducking, normalización)

Misma pieza que la práctica 02, retemporizada a la voz (16 s).

## Qué se hizo
1. **Voz en off** con Piper TTS (local, sin servicios en línea), voz `es_AR-daniela-high`. Una línea por plano (`lines.txt`); cada una entra un beat después del corte.
2. **Video atado a la voz:** marcas de tiempo por palabra con faster-whisper (`word_timestamps=True`). Cada número aparece en la palabra que lo nombra ("mitad" a 7,08 s → "≈50 %"; "diez por ciento" a 10,94 s → "≈10 %"). Ver `sincronia.png`: fotogramas justo antes y justo después.
3. **Música sintetizada** (`musica.py`, numpy): 120 BPM, parche grave en cada beat, *rim* en los contratiempos, tom + platillo en cada corte, colchón en re menor, **un beat de silencio** antes del cierre (recurso del STYLE.md).
4. **Ducking:** `sidechaincompress` con la voz como señal de control.
5. **Normalización** en dos pasadas con `loudnorm` → AAC 192 kbps, 48 kHz.

## Mediciones (nivel A)
| Qué | Objetivo | Resultado |
|---|---|---|
| Sonoridad integrada | −14 LUFS | **−14,1 LUFS** |
| Pico real | ≤ −1 dBTP | **−1,4 dBFS** (primera versión: −0,9, corregida bajando el objetivo a −1,5 antes de AAC) |
| Música bajo la voz | ~ −10 dB | **−8,6 / −10,0 dB**; sin voz: 0,0 dB (primera versión: −15/−17 dB, demasiado) |
| Golpes en los cortes | ±15 ms | **±1,1 ms** en los 4 cortes |
| Número en pantalla vs. palabra | en la palabra | ≤ 0,17 s después |

Errores de método corregidos: medir el golpe por pico máximo daba +43 ms en un corte, cuando el ataque real estaba a +0,8 ms; estimar el ducking restando la voz de la mezcla daba números incoherentes. Medir la rama de música por separado resolvió las dos cosas.

## Límites
- **Voz sintética:** Whisper entendió "vico" por "rico" y "seco" por "cerca". Puede ser un error del reconocimiento o una pronunciación imperfecta: **hay que escucharla**. Para publicar conviene una voz humana.
- La voz se entrenó con OpenSLR 61, que tiene licencia **CC BY-SA 4.0**. Hay que dar crédito: «Voz: Piper `es_AR-daniela-high` (datos: OpenSLR 61, CC BY-SA 4.0)». No queda claro si la licencia se extiende al audio que genera el modelo; ver dudas.
- El dato de Oxfam (2015) sigue **sin verificar en línea** (ver práctica 02).

## Reproducir
```bash
npm i && npm run render && bash mezclar.sh
```
