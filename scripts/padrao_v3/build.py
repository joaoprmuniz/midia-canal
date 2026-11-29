import subprocess, numpy as np, json, sys
from PIL import Image
from scipy.ndimage import gaussian_filter1d
S='/mnt/user-data/uploads/Downloads/nasa-menon-2026-09-24-medium.mp4'
T0,T1=1071.28,1131.50
D=T1-T0; FPS=30; N=int(round(D*FPS))
# pass 1: tracking low-res
w,h=270,152
raw=subprocess.run(['ffmpeg','-v','error','-ss',str(T0),'-t',str(D),'-i',S,'-vf',f'fps={FPS},scale={w}:{h}','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
fr=np.frombuffer(raw,np.uint8).reshape(-1,h,w,3).astype(int)
N=min(N,len(fr))
man=np.zeros(N,bool); xs_=np.full(N,np.nan)
for i in range(N):
    f=fr[i]; m=(f[...,0]>190)&(f[...,1]>190)&(f[...,2]<170)&(f[...,0]-f[...,2]>60)
    if m.sum()>=15:
        man[i]=True; xs_[i]=np.median(np.nonzero(m)[1])/w
# smooth x within man runs
cx=np.zeros(N)
i=0
while i<N:
    j=i
    while j<N and man[j]==man[i]: j+=1
    if man[i]:
        seg=xs_[i:j]; ok=~np.isnan(seg)
        seg=np.interp(np.arange(len(seg)),np.nonzero(ok)[0],seg[ok]) if ok.any() else np.full(len(seg),0.42)
        cx[i:j]=gaussian_filter1d(seg,30,mode='nearest')*1080
    else: cx[i:j]=0.56*1080
    i=j
runs=[(k,man[k]) for k in range(N) if k==0 or man[k]!=man[k-1]]
print('runs (t_out,man):',[(round(k/FPS,2),m) for k,m in runs])
ZO=[(1077.30,1078.70,1.09),(1081.55,1083.10,1.11),(1089.95,1091.10,1.07),(1097.45,1098.45,1.08),(1104.7,1106.0,1.06),(1115.45,1117.0,1.10),(1124.0,1130.9,1.06)]
def ss(x): x=min(max(x,0),1); return x*x*(3-2*x)
def zoom(ts):
    z=1.0
    for a,b,zz in ZO:
        r=min(0.45,(b-a)/2)
        wgt=ss((ts-a)/r)*(1-ss((ts-(b-r))/r)) if a<=ts<=b else 0
        z=max(z,1+(zz-1)*wgt)
    return z
json.dump({'ZO':ZO,'T0':T0,'D':D},open('meta.json','w'))
# pass 2
enc=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-preset','fast','-crf','12','-pix_fmt','yuv420p','video_raw.mp4'],stdin=subprocess.PIPE)
dec=subprocess.Popen(['ffmpeg','-v','error','-ss',str(T0),'-t',str(D),'-i',S,'-vf','fps=30','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
fs=1080*608*3
for i in range(N):
    b=dec.stdout.read(fs)
    if len(b)<fs: print('short at',i); break
    im=Image.fromarray(np.frombuffer(b,np.uint8).reshape(608,1080,3))
    z=zoom(T0+i/FPS)
    cw,ch=342/z,608/z
    x0=min(max(cx[i]-cw/2,0),1080-cw); y0=min(max(304-ch/2,0),608-ch)
    out=im.resize((1080,1920),Image.LANCZOS,box=(x0,y0,x0+cw,y0+ch))
    enc.stdin.write(out.tobytes())
enc.stdin.close(); enc.wait(); print('done',N)
