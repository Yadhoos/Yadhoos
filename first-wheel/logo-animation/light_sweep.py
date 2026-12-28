"""Plain light sweep outro: python3 light_sweep.py <output folder>   (writes 4K and 1080)"""
import sys; O=sys.argv[1]; sys.argv=['x','headlights','2']
from outros import *
END=4.0; MOVE=1.95; u=(xx+(yy-CY)*.62-CX).astype(f32); a1=A[...,0]; RIM=np.clip(a1-G(a1,3),0,1)
def frame(i):
    t=i/FPS; q=min(t/MOVE,1); x0=-650+1500*(.5*q+.5*float(ss(0,1,q)))
    lit=ss(40,-160,u-x0).astype(f32)[...,None]; edge=RIM*np.exp(-((u-x0-60)/200)**2); band=np.exp(-((u-x0)/50)**2)
    c=glow(.05*float(ss(0,.5,t)))*(1-A)+L*lit+(edge*1.3+band*a1*.85)[...,None]*f32([.88,.95,1])
    fl=np.exp(-((u-x0)/26)**2)*np.exp(-((yy-CY-30)/360)**4)*.13*float(ss(0,.2,t)*ss(1,.85,q))
    return finish(bloom((c+(fl*(1-a1))[...,None]*GOLD).astype(f32),.85,.3))
def sound(path):
    n=int(END*SR); t=np.arange(n)/SR; r=np.random.default_rng(3); out=np.zeros((n,2)); p=np.clip(t/MOVE,0,1)
    def band(lo,hi):
        x=np.fft.rfft(r.normal(size=n)); f=np.fft.rfftfreq(n,1/SR); x*=np.exp(-(np.maximum(lo-f,0)/lo*3)**2-(np.maximum(f-hi,0)/hi*3)**2); x=np.fft.irfft(x,n); return x/x.std()
    air=np.exp(-((t-.95)/.42)**2)            # soft pass of air, left to right with the light
    for ch in (0,1): out[:,ch]+=(band(500,2600)*.10+band(4000,10000)*.028)*air*(.35+.65*(p if ch else 1-p))
    tail=lambda q,d,a=60:np.where(q>0,np.exp(-np.maximum(q,0)*d)*(1-np.exp(-np.maximum(q,0)*a)),0)
    q=t-1.42; warm=sum(np.sin(2*np.pi*f*t+i)*a for i,(f,a) in enumerate(((73.4,.30),(110,.16),(146.8,.12),(220,.05))))*(ss(.3,1.45,t)*np.where(q>0,np.exp(-np.maximum(q,0)*1.5),1)); out+=warm[:,None]
    for k,f in enumerate((587.3,880,1174.7,1760)):
        for ch in (0,1): z=q-.05*k-.005*ch*k; out[:,ch]+=np.sin(2*np.pi*f*z)*tail(z,2.4)*.06/(1+.35*k)
    for d,k in ((.037,.25),(.071,.2),(.113,.15),(.173,.1)): m=int(d*SR); out[m:]+=out[:-m][:,::-1]*k
    out*=ss(END-.03,END-1.0,t)[:,None]; out*=.6/np.abs(out).max(); wavfile.write(path,SR,(out*32767).astype(np.int16))
if __name__=='__main__':
    wav='/tmp/fw_sweep.wav'; sound(wav); enc='-pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 256k -movflags +faststart'; cm='out_color_matrix=bt709:out_range=tv'
    p_=subprocess.Popen(f'ffmpeg -y -loglevel error -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r {FPS} -i - -i {wav} -filter_complex [0:v]split[a][b];[a]scale={cm}[x];[b]scale=1080:1920:flags=lanczos:{cm}[y] -map [x] -map 1:a -c:v libx264 -preset medium -crf 15 {enc} {O}/first-wheel-outro-light-sweep-4k.mp4 -map [y] -map 1:a -c:v libx264 -preset slow -crf 13 {enc} {O}/first-wheel-outro-light-sweep-1080.mp4'.split(),stdin=subprocess.PIPE)
    last=int(MOVE*FPS)+2
    with Pool(4) as p:
        for f in p.imap(frame,range(last)): p_.stdin.write(f.tobytes())
    for _ in range(round(END*FPS)-last): p_.stdin.write(f.tobytes())      # logo holds perfectly still
    p_.stdin.close(); sys.exit(p_.wait())
