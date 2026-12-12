#!/usr/bin/env python3
"""Trilha sincronizada (skill ignite-efeitos-video): batida a -16 dB desde o segundo 0, heróis 0 dB, demais -8 dB,
pico -1 dBFS, depois loudnorm -14 LUFS. Uso: python3 mix.py <video_mudo.mp4> <sound-map.json> <pasta_sons> <saida.mp4>
Gera <saida>.sfx.wav para o check.py."""
import json, sys, os, subprocess
import numpy as np
from scipy.io import wavfile
SR = 48000
def db(x): return 10 ** (x / 20)
def load(p):
    sr, x = wavfile.read(p); assert sr == SR; return x.astype(np.float64) / 32767
def bed(n, bpm=112):
    out = np.zeros(n); beat = 60 / bpm; t = np.arange(int(0.25 * SR)) / SR
    kick = np.sin(2 * np.pi * np.cumsum(120 * np.exp(-t * 25) + 45) / SR) * np.exp(-t * 14)
    hat = np.random.default_rng(3).standard_normal(int(0.04 * SR)) * np.exp(-np.arange(int(0.04 * SR)) / (0.006 * SR)) * 0.35
    k = 0
    while k * beat * SR < n:
        i = int(k * beat * SR); j = min(n, i + len(kick)); out[i:j] += kick[:j - i]
        h = int((k + 0.5) * beat * SR)
        if h < n: j = min(n, h + len(hat)); out[h:j] += hat[:j - h]
        k += 1
    return out / (np.max(np.abs(out)) + 1e-9)
video, smap, sons, out = sys.argv[1:5]
m = json.load(open(smap)); meta = json.load(open(os.path.join(sons, 'sons.json')))
fps, frames = m['fps'], m['frames']; n = int(frames / fps * SR)
sfx = np.zeros(n)
for c in m['cues']:
    x = load(os.path.join(sons, c['type'] + '.wav'))
    st = int(round(c['frame'] / fps * SR - meta[c['type']]['attack_s'] * SR))
    a, b = max(0, st), min(n, st + len(x))
    if b > a: sfx[a:b] += x[a - st:b - st] * db(0 if c.get('hero') else -8)
fl = int(0.9 * SR); fade = np.ones(n); fade[-fl:] = np.linspace(1, 0, fl) ** 1.5
mix = sfx + bed(n) * db(-16) * fade
pk = np.abs(mix).max()
if pk > db(-1): mix *= db(-1) / pk; sfx *= db(-1) / pk
wavfile.write(out + '.sfx.wav', SR, (sfx * 32767).astype(np.int16))
wavfile.write(out + '.mix.wav', SR, (mix * 32767).astype(np.int16))
here = os.path.dirname(os.path.abspath(__file__))
# limitador antes do loudnorm: efeitos esparsos têm pico alto e não chegariam a -14 LUFS com TP -1 (muda ganho, não tempo)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', out + '.mix.wav', '-af', 'volume=18dB,alimiter=limit=0.5:attack=0.5:release=40:level=false', '-ar', str(SR), out + '.lim.wav'], check=True)
subprocess.run(['python3', os.path.join(here, 'loudnorm.py'), out + '.lim.wav', out + '.14.wav'], check=True)
os.remove(out + '.lim.wav')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', video, '-i', out + '.14.wav', '-map', '0:v:0', '-map', '1:a:0', '-c:v', 'copy',
                '-c:a', 'aac', '-b:a', '192k', '-shortest', '-map_metadata', '-1', '-movflags', '+faststart', out], check=True)
os.remove(out + '.mix.wav'); os.remove(out + '.14.wav')
print('ok', out, len(m['cues']), 'cues')
