# Música sintetizada para la práctica 04 (UTE AMBIENTE): 120 BPM, 27,5 s, golpes en los cortes de plano.
# Colchón en re menor hasta el cierre; en el cierre sube a fa mayor (relativo mayor): de la denuncia a la propuesta.
import numpy as np, soundfile as sf
SR, DUR, BEAT = 44100, 27.5, 0.5
CUTS = [0.0, 4.5, 11.0, 15.5, 20.5]   # inicios de plano = acentos
SILENCIO = (20.0, 20.5)                # un beat sin batería antes del cierre
n = int(SR * DUR); L = np.zeros(n); R = np.zeros(n)
rng = np.random.default_rng(1)
def add(sig, t, pan=0.0, g=1.0):
    i = int(t * SR); j = min(n, i + len(sig)); s = sig[: j - i] * g
    L[i:j] += s * (1 - pan) / 2 * 2 ** 0.5; R[i:j] += s * (1 + pan) / 2 * 2 ** 0.5
def env(d, a=0.002, k=8.0):
    t = np.arange(int(d * SR)) / SR; return np.minimum(t / a, 1) * np.exp(-k * t), t
def drum(f0=70, d=0.45):                # parche grave con caída de tono
    e, t = env(d, k=9); f = f0 * (1 + 1.5 * np.exp(-30 * t)); return np.sin(2 * np.pi * np.cumsum(f) / SR) * e
def rim(d=0.06):
    e, t = env(d, k=60); return (np.sin(2 * np.pi * 1800 * t) * 0.5 + rng.standard_normal(len(t)) * 0.5) * e
def crash(d=1.6):
    e, t = env(d, a=0.001, k=3.2); x = rng.standard_normal(len(t)); x = np.diff(x, prepend=0); return x * e
def tom(f0=110, d=0.5):
    e, t = env(d, k=7); f = f0 * (1 + 0.6 * np.exp(-20 * t)); return np.sin(2 * np.pi * np.cumsum(f) / SR) * e
def muted(t): return SILENCIO[0] <= t < SILENCIO[1]
b = 0.0
while b < DUR - 0.25:
    if not muted(b):
        add(drum(), b, g=0.55 if (b / BEAT) % 2 == 0 else 0.35)
        add(rim(), b + BEAT / 2, pan=0.4, g=0.18)
    b += BEAT
for c in CUTS:
    add(tom(), c, pan=-0.2, g=0.6); add(crash(), c, pan=0.3, g=0.22)
# colchón grave (re menor), sube y baja suave; se calla en el silencio y al final
t = np.arange(n) / SR
menor = sum(np.sin(2 * np.pi * f * t + p) for f, p in [(73.42, 0), (110.0, 1), (146.83, 2), (174.61, 3)])
mayor = sum(np.sin(2 * np.pi * f * t + p) for f, p in [(87.31, 0), (130.81, 1), (174.61, 2), (220.0, 3)])
x = np.clip((t - CUTS[-1]) / 0.3, 0, 1)            # cambio de acorde en el último corte
pad = menor * (1 - x) + mayor * x
amp = 0.05 * np.clip(t / 1.0, 0, 1) * np.clip((DUR - t) / 1.2, 0, 1)
amp[(t >= SILENCIO[0]) & (t < SILENCIO[1])] *= 0.15
add(pad * amp, 0.0)
m = max(abs(L).max(), abs(R).max()); sf.write("musica.wav", np.stack([L, R], 1) / m * 0.8, SR)
print("ok", len(CUTS), "acentos")
