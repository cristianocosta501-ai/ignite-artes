#!/usr/bin/env python3
"""Confere se cada som acertou o frame do movimento.

Uso: python3 check.py <saida.mp4.sfx.wav> <sound-map.json> [tolerancia_frames=1]
"""
import json, sys
import numpy as np
from scipy.io import wavfile


def main():
    wav, smap = sys.argv[1], sys.argv[2]
    tol = float(sys.argv[3]) if len(sys.argv) > 3 else 1.0
    sr, x = wavfile.read(wav)
    x = np.abs(x.astype(np.float64) / 32767)
    k = int(0.003 * sr)
    e = np.convolve(x, np.ones(k) / k, mode='same')
    ldb = 20 * np.log10(e + 1e-5)
    lag = int(0.004 * sr)
    flux = np.zeros_like(ldb)
    flux[lag:] = np.maximum(0, ldb[lag:] - ldb[:-lag])
    m = json.load(open(smap))
    fps = m['fps']
    cues = sorted(m['cues'], key=lambda c: c['frame'])
    ok, rows = 0, []
    for i, c in enumerate(cues):
        t = c['frame'] / fps
        prev_t = cues[i - 1]['frame'] / fps if i else -1
        next_t = cues[i + 1]['frame'] / fps if i + 1 < len(cues) else 1e9
        lo = max(0, t - 4 / fps, (prev_t + t) / 2)
        hi = min(len(e) / sr, t + 4 / fps, (t + next_t) / 2)
        a, b = int(lo * sr), int(hi * sr)
        if b <= a:
            rows.append((c, None)); continue
        if c['type'] in ('whoosh', 'riser'):
            seg = e[a:b]
            j = int(np.argmax(seg))
        else:
            seg = flux[a:b]
            j = int(np.argmax(seg))
        found = (a + j) / sr
        off = (found - t) * fps
        good = abs(off) <= tol
        ok += good
        rows.append((c, off))
    for c, off in rows:
        flag = 'OK ' if off is not None and abs(off) <= tol else 'ERRO'
        print(f"{flag} frame {c['frame']:>4} {c['type']:<7} {'HERÓI' if c.get('hero') else '     '} desvio {off if off is None else round(off, 2)} frames  {c.get('what','')}")
    print(f'RESULTADO: {ok}/{len(cues)} sons no frame (tolerância ±{tol:g})')
    sys.exit(0 if ok == len(cues) else 1)


if __name__ == '__main__':
    main()
