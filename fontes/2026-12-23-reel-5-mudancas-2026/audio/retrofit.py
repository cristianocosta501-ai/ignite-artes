"""Uso: python3 retrofit.py <orig.mp4> <sound-map.json> <pasta_sons> <saida.mp4> [--bed-db -8]
Mantém o áudio original como trilha (atenuado), soma os efeitos (heróis 0 dB, demais -8 dB),
limita o pico em -1 dBFS e normaliza para -14 LUFS e passa um limitador final (o AAC somava pico acima de -1 dBFS). Gera <saida>.sfx.wav para o check.py."""
import json, sys, os, subprocess, numpy as np
from scipy.io import wavfile
SR=48000
def db(x): return 10**(x/20)
orig,smap,sons,out=sys.argv[1:5]
bed_db=float(sys.argv[sys.argv.index('--bed-db')+1]) if '--bed-db' in sys.argv else -8.0
m=json.load(open(smap)); meta=json.load(open(os.path.join(sons,'sons.json')))
fps,frames=m['fps'],m['frames']; n=int(frames/fps*SR)
raw=subprocess.run(['ffmpeg','-v','error','-i',orig,'-vn','-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout
bed=np.frombuffer(raw,np.float32).reshape(-1,2).astype(float)
bed=np.pad(bed,((0,max(0,n-len(bed))),(0,0)))[:n]
sfx=np.zeros(n)
for c in m['cues']:
    sr,x=wavfile.read(os.path.join(sons,c['type']+'.wav')); x=x/32767
    st=int(round(c['frame']/fps*SR-meta[c['type']]['attack_s']*SR))
    a,b=max(0,st),min(n,st+len(x))
    if b>a: sfx[a:b]+=x[a-st:b-st]*db(0 if c.get('hero') else -8)
mix=bed*db(bed_db)+sfx[:,None]
pk=np.abs(mix).max()
if pk>db(-1): mix*=db(-1)/pk; sfx*=db(-1)/pk
wavfile.write(out+'.sfx.wav',SR,(sfx*32767).astype(np.int16))
wavfile.write(out+'.mix.wav',SR,(mix*32767).astype(np.int16))
here=os.path.dirname(os.path.abspath(__file__))
subprocess.run(['python3',os.path.join(here,'loudnorm.py'),out+'.mix.wav',out+'.14.wav'],check=True)
subprocess.run(['ffmpeg','-v','error','-y','-i',orig,'-i',out+'.14.wav','-map','0:v:0','-map','1:a:0','-c:v','copy','-af','volume=1.3dB,alimiter=limit=0.66:attack=2:release=40:level=disabled:latency=1','-c:a','aac','-b:a','192k','-shortest','-map_metadata','-1','-movflags','+faststart',out],check=True)
os.remove(out+'.mix.wav'); os.remove(out+'.14.wav')
print('ok',out,len(m['cues']),'cues')
