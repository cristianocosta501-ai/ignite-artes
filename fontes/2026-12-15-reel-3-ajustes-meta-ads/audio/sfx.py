#!/usr/bin/env python3
"""Sintetiza a biblioteca de efeitos sonoros (sem licença de terceiros).

Uso: python3 sfx.py <pasta_saida>
Gera <tipo>.wav (48 kHz, mono) e sons.json com o deslocamento do ATAQUE
(pico do transiente) de cada arquivo, em segundos. O mixer usa esse valor
para que o pico caia exatamente no frame do movimento.
"""
import json, sys, os
import numpy as np
from scipy.io import wavfile

SR = 48000
rng = np.random.default_rng(7)


def env(n, a, d):
    """envelope ataque/decaimento exponencial (amostras)"""
    e = np.ones(n)
    a = max(1, a)
    e[:a] = np.linspace(0, 1, a)
    e[a:] = np.exp(-np.arange(n - a) / max(1, d))
    return e


def lp(x, cutoff):
    from scipy.signal import butter, lfilter
    b, a = butter(2, cutoff / (SR / 2), 'low')
    return lfilter(b, a, x)


def hp(x, cutoff):
    from scipy.signal import butter, lfilter
    b, a = butter(2, cutoff / (SR / 2), 'high')
    return lfilter(b, a, x)


def bp(x, lo, hi):
    return lp(hp(x, lo), hi)


def tick():
    n = int(0.06 * SR); t = np.arange(n) / SR
    s = np.sin(2 * np.pi * 2400 * t) * env(n, 24, 0.008 * SR)
    s += bp(rng.standard_normal(n), 3000, 9000) * env(n, 12, 0.004 * SR) * 0.5
    return s


def click():
    n = int(0.08 * SR); t = np.arange(n) / SR
    s = np.sin(2 * np.pi * 1300 * t) * env(n, 30, 0.012 * SR)
    s += hp(rng.standard_normal(n), 4000) * env(n, 10, 0.003 * SR) * 0.6
    return s


def key():
    n = int(0.05 * SR); t = np.arange(n) / SR
    s = bp(rng.standard_normal(n), 1500, 6000) * env(n, 8, 0.006 * SR)
    s += np.sin(2 * np.pi * 180 * t) * env(n, 20, 0.01 * SR) * 0.4
    return s


def press():  # letterpress: batida seca e grave
    n = int(0.18 * SR); t = np.arange(n) / SR
    f = 140 * np.exp(-t * 18) + 60
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 40, 0.05 * SR)
    s += lp(rng.standard_normal(n), 2500) * env(n, 20, 0.012 * SR) * 0.5
    return s


def thump():
    n = int(0.35 * SR); t = np.arange(n) / SR
    f = 110 * np.exp(-t * 12) + 45
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 60, 0.11 * SR)
    s += lp(rng.standard_normal(n), 900) * env(n, 30, 0.03 * SR) * 0.4
    return s


def impact():
    n = int(0.9 * SR); t = np.arange(n) / SR
    f = 90 * np.exp(-t * 6) + 38
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 80, 0.18 * SR)
    s += lp(rng.standard_normal(n), 3000) * env(n, 40, 0.08 * SR) * 0.6
    s += hp(rng.standard_normal(n), 5000) * env(n, 20, 0.02 * SR) * 0.3
    return s


def whoosh():  # cauda ANTES do pico: 0,30 s de subida, pico, 0,15 s de queda
    pre, post = int(0.30 * SR), int(0.15 * SR)
    n = pre + post
    noise = rng.standard_normal(n)
    e = np.concatenate([np.linspace(0, 1, pre) ** 2.2, np.exp(-np.arange(post) / (0.04 * SR))])
    lo = lp(noise, 1200) * (1 - np.linspace(0, 1, n))
    hi = bp(noise, 1500, 7000) * np.linspace(0, 1, n)
    return (lo + hi) * e


def riser():
    pre, post = int(0.6 * SR), int(0.08 * SR)
    n = pre + post; t = np.arange(n) / SR
    f = np.linspace(180, 1400, n)
    tone = np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.35
    noise = bp(rng.standard_normal(n), 2000, 9000) * 0.6
    e = np.concatenate([np.linspace(0, 1, pre) ** 2.5, np.exp(-np.arange(post) / (0.02 * SR))])
    return (tone + noise) * e


def glitch():
    n = int(0.27 * SR)
    s = np.zeros(n)
    i = 0
    while i < n:
        L = int(rng.integers(300, 1600))
        f = float(rng.choice([220, 440, 880, 1760, 3520]))
        t = np.arange(min(L, n - i)) / SR
        s[i:i + len(t)] = np.sign(np.sin(2 * np.pi * f * t)) * rng.uniform(0.3, 1.0)
        i += L + int(rng.integers(0, 600))
    s = s * env(n, 10, 0.12 * SR)
    s[:200] *= 0
    s[200:260] = np.linspace(0, 1, 60) * 1.0
    return s


def send():
    n = int(0.16 * SR); t = np.arange(n) / SR
    f = 600 + 1400 * (t / t[-1]) ** 1.5
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 60, 0.05 * SR) * 0.8


def receive():
    out = np.zeros(int(0.32 * SR))
    for k, (f, d) in enumerate([(880, 0.0), (1320, 0.09)]):
        n = int(0.22 * SR); t = np.arange(n) / SR; i = int(d * SR)
        s = (np.sin(2 * np.pi * f * t) + 0.3 * np.sin(2 * np.pi * 2 * f * t)) * env(n, 40, 0.06 * SR)
        out[i:i + n] += s[:len(out) - i]
    return out


def typing():
    gaps = [0, 0.11, 0.19, 0.31, 0.40, 0.52]
    out = np.zeros(int(0.62 * SR))
    for j, g in enumerate(gaps):
        k = key() * (1.0 if j == 0 else rng.uniform(0.55, 0.8)); i = int(g * SR)
        out[i:i + len(k)] += k[:len(out) - i]
    return out


def pop():
    n = int(0.09 * SR); t = np.arange(n) / SR
    f = 300 + 900 * (t / t[-1])
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 15, 0.02 * SR)


def stamp():
    n = int(0.3 * SR); t = np.arange(n) / SR
    f = 160 * np.exp(-t * 25) + 70
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 20, 0.04 * SR)
    s += bp(rng.standard_normal(n), 800, 5000) * env(n, 10, 0.025 * SR) * 0.8
    return s


def scribble():
    out = np.zeros(int(0.5 * SR))
    for i0, L in [(0.0, 0.14), (0.17, 0.12), (0.32, 0.16)]:
        n = int(L * SR); i = int(i0 * SR)
        s = bp(rng.standard_normal(n), 2500, 8000) * np.sin(np.linspace(0, np.pi, n)) ** 0.6
        out[i:i + n] += s[:len(out) - i]
    out[:40] = np.linspace(0, 1, 40) * out[40]
    return out


def poof():
    n = int(0.35 * SR)
    return lp(rng.standard_normal(n), 1800) * env(n, int(0.02 * SR), 0.09 * SR)


def chime():
    n = int(1.1 * SR); t = np.arange(n) / SR
    s = sum(np.sin(2 * np.pi * f * t) * a for f, a in [(1046.5, 1), (1318.5, 0.7), (1568, 0.5), (2093, 0.25)])
    return s * env(n, 30, 0.35 * SR)


GEN = dict(tick=tick, click=click, key=key, press=press, thump=thump, impact=impact,
           whoosh=whoosh, riser=riser, glitch=glitch, send=send, receive=receive, typing=typing,
           pop=pop, stamp=stamp, scribble=scribble, poof=poof, chime=chime)


def main(out):
    os.makedirs(out, exist_ok=True)
    meta = {}
    for name, fn in GEN.items():
        x = fn().astype(np.float64)
        x = x / (np.max(np.abs(x)) + 1e-9) * 0.89
        e = np.abs(x)
        k = int(0.004 * SR)
        e = np.convolve(e, np.ones(k) / k, mode='same')
        attack = int(np.argmax(e >= 0.9 * e.max()))
        wavfile.write(os.path.join(out, f'{name}.wav'), SR, (x * 32767).astype(np.int16))
        meta[name] = {'attack_s': round(attack / SR, 5), 'dur_s': round(len(x) / SR, 4)}
    with open(os.path.join(out, 'sons.json'), 'w') as fh:
        json.dump(meta, fh, indent=1)
    print(json.dumps(meta, indent=1))


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'sons')
