# lista os frames em que um movimento começa (diferença entre frames sobe de ~0)
import sys, subprocess, numpy as np
v=sys.argv[1]; W,H=108,192
raw=subprocess.run(['ffmpeg','-v','error','-i',v,'-vf',f'scale={W}:{H},format=gray','-f','rawvideo','-'],capture_output=True,check=True).stdout
f=np.frombuffer(raw,np.uint8).reshape(-1,H,W).astype(float)
d=np.r_[0,np.abs(np.diff(f,axis=0)).mean(axis=(1,2))]
thr=float(sys.argv[2]) if len(sys.argv)>2 else 0.15
starts=[];moving=False;quiet=0
for i,x in enumerate(d):
    if x>thr:
        if not moving: starts.append((i,round(d[i:i+12].max(),2)))
        moving=True;quiet=0
    else:
        quiet+=1
        if quiet>=3: moving=False
print(len(f),'frames');print(starts)
