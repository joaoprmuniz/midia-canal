import subprocess, numpy as np, json
S='/mnt/user-data/uploads/Downloads/nasa-menon-2026-09-24-medium.mp4'
T0,T1=1073.6,1131.0
w,h=270,152
raw=subprocess.run(['ffmpeg','-v','error','-ss',str(T0),'-t',str(T1-T0),'-i',S,'-vf',f'fps=10,scale={w}:{h}','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
fr=np.frombuffer(raw,np.uint8).reshape(-1,h,w,3).astype(int)
out=[]
for i,f in enumerate(fr):
    r,g,b=f[...,0],f[...,1],f[...,2]
    m=(r>190)&(g>190)&(b<170)&(r-b>60)
    ys,xs=np.nonzero(m)
    if m.sum()<40: out.append((i/10,None,int(m.sum()),None)); continue
    out.append((i/10,float(np.median(xs))/w,int(m.sum()),float(np.median(ys))/h))
json.dump(out,open('track.json','w'))
for o in out[::5]: print(o)
