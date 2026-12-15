# sfx.py <out dir> : our own synthesised effects (no downloads, deterministic). Needs numpy.
# tick: counter landing click. pop: a label lands. send: a soft swoosh plus a bright two-note ping. whoosh: spare.
import os, sys, wave
import numpy as np
SR = 48000; out = sys.argv[1]; os.makedirs(out, exist_ok=True); rng = np.random.default_rng(11)
t = lambda d: np.arange(int(SR * d)) / SR
def env(n, a=0.002, r=0.05):
    e = np.ones(n); ai = max(1, int(SR * a)); e[:ai] = np.linspace(0, 1, ai); return e * np.exp(-np.arange(n) / (SR * r))
def save(name, x):
    x = x / (np.abs(x).max() + 1e-9) * 0.7
    with wave.open(os.path.join(out, name + '.wav'), 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x * 32767).astype(np.int16).tobytes())
x = t(0.09); save('tick', np.sin(2 * np.pi * 2400 * x) * env(len(x), 0.0005, 0.012) + rng.standard_normal(len(x)) * env(len(x), 0.0003, 0.004) * 0.6)
x = t(0.14); f = 900 + 500 * np.exp(-x * 40); save('pop', np.sin(2 * np.pi * np.cumsum(f) / SR) * env(len(x), 0.001, 0.035))
x = t(0.5); n = rng.standard_normal(len(x)); sw = np.convolve(n, np.ones(24) / 24, 'same') * np.sin(np.pi * np.clip(x / 0.28, 0, 1)) * (x < 0.28)
ping = (np.sin(2 * np.pi * 1320 * x) * env(len(x), 0.002, 0.08) + np.roll(np.sin(2 * np.pi * 1760 * x) * env(len(x), 0.002, 0.12), int(0.07 * SR)) * 0.8) * (x > 0.0)
save('send', sw * 0.5 + np.roll(ping, int(0.12 * SR)) * 0.7)
x = t(0.3); n = rng.standard_normal(len(x)); save('whoosh', np.convolve(n, np.ones(16) / 16, 'same') * np.sin(np.pi * x / 0.3))
x = t(0.06); save('faint', np.sin(2 * np.pi * 3200 * x) * env(len(x), 0.0004, 0.006) * 0.5 + rng.standard_normal(len(x)) * env(len(x), 0.0002, 0.003) * 0.5)   # a soft tap
print('wrote tick pop send whoosh faint to', out)
