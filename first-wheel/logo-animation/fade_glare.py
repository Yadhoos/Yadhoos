"""Simplest outro: pure black, logo fades in from the left, one glare passes. python3 fade_glare.py <output folder>"""
import sys; O=sys.argv[1]; sys.argv=['x','headlights','2']
from outros import *
END=3.0; G0_,GD=.80,.9; u=(xx+(yy-CY)*.62-CX).astype(f32)
def frame(i):
    t=i/FPS; p=min(t/.75,1); e=-560+1420*(.6*p+.4*float(eo(p,2))); fade=ss(e,e-400,u).astype(f32); g=float(np.clip((t-G0_)/GD,0,1)); x0=-620+1340*(.4*g+.6*float(ss(0,1,g)))
    base=.95+.05*ss(60,-120,u-x0).astype(f32)                       # logo reaches full brightness behind the glare
    c=L*(base*fade)[...,None]
    if 0<g<1:
        b=(np.exp(-((u-x0)/48)**2)+.45*np.exp(-((u-x0+112)/15)**2))[...,None]*A*f32([.92,.97,1])*.95
        c=c+b+(G(b,7)*.16+G(b,26)*.12)
    return finish(c.astype(f32))
def sound(path):
    n=int(END*SR); t=np.arange(n)/SR; r=np.random.default_rng(3); out=np.zeros((n,2)); q=t-G0_-.30
    env=lambda q,d,a=60:np.where(q>0,np.exp(-np.maximum(q,0)*d)*(1-np.exp(-np.maximum(q,0)*a)),0)
    swell=ss(0,.7,t)*np.where(t>.8,np.exp(-np.maximum(t-.8,0)*1.2),1)
    out+=(sum(np.sin(2*np.pi*f*t+k)*a for k,(f,a) in enumerate(((73.4,.26),(110,.15),(146.8,.13),(220,.06),(293.7,.03))))*swell)[:,None]
    x=np.fft.rfft(r.normal(size=n)); f=np.fft.rfftfreq(n,1/SR); x*=np.exp(-(np.maximum(3000-f,0)/1500)**2-(np.maximum(f-9000,0)/4000)**2); air=np.fft.irfft(x,n); air/=air.std(); p=np.clip((t-G0_)/GD,0,1); e=np.exp(-((t-G0_-.45)/.22)**2)*.045
    for ch in (0,1):
        out[:,ch]+=air*e*(.35+.65*(p if ch else 1-p))
        for k,fr in enumerate((1174.7,1760,2349.3,3520)): z=q-.06*k-.005*ch*k; out[:,ch]+=np.sin(2*np.pi*fr*z)*env(z,2.6)*.055/(1+.3*k)
    for d,k in ((.037,.25),(.071,.2),(.113,.15),(.173,.1)): m=int(d*SR); out[m:]+=out[:-m][:,::-1]*k
    out*=ss(END-.03,END-1.0,t)[:,None]; out*=.6/np.abs(out).max(); wavfile.write(path,SR,(out*32767).astype(np.int16))
if __name__=='__main__':
    wav='/tmp/fw_fade.wav'; sound(wav); enc='-pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 256k -movflags +faststart'; cm='out_color_matrix=bt709:out_range=tv'; N=f'{O}/first-wheel-outro-fade-left'
    p_=subprocess.Popen(f'ffmpeg -y -loglevel error -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r {FPS} -i - -i {wav} -filter_complex [0:v]split[a][b];[a]scale={cm}[x];[b]scale=1080:1920:flags=lanczos:{cm}[y] -map [x] -map 1:a -c:v libx264 -preset medium -crf 15 {enc} {N}-4k.mp4 -map [y] -map 1:a -c:v libx264 -preset slow -crf 13 {enc} {N}-1080.mp4'.split(),stdin=subprocess.PIPE)
    last=int((G0_+GD)*FPS)+2
    with Pool(4) as p:
        for f in p.imap(frame,range(last)): p_.stdin.write(f.tobytes())
    for _ in range(round(END*FPS)-last): p_.stdin.write(f.tobytes())
    p_.stdin.close(); sys.exit(p_.wait())
