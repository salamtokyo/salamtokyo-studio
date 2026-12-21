import sys; sys.path.insert(0,'/home/claude/gem')
import vox, numpy as np
SR = vox.SR
def agc(y, target=.085, maxg=4.0, win=.12):
    """Even out loudness inside a phrase (lifts whispered starts), then normalise."""
    y = y.astype(np.float32); k = int(win * SR)
    e = np.sqrt(np.convolve(y ** 2, np.ones(k) / k, 'same')) + 1e-5
    act = e > e.max() * .06
    g = np.where(act, np.clip(target / e, .5, maxg), 1.0)
    g = np.convolve(g, np.ones(k * 2) / (k * 2), 'same')       # smooth gain changes
    z = y * g
    r = np.sqrt(np.mean(z[act] ** 2)) if act.any() else 1
    z = z * (target / (r + 1e-9))
    pk = np.abs(z).max();
    if pk > .95: z *= .95 / pk
    return z
L=lambda f: vox.load(f+'.wav'); Y=L('t24/y'); A=L('t24/a'); V=L('t24/v'); C1=L('t23/c1'); C2=L('t23/c2'); HAI=L('t23/hai'); DOZO=L('t23/dozo')
c=lambda y,a,b: y[int(a*SR):int(b*SR) if b else None]
y=lambda a,b: agc(vox.prep(c(Y,a,b),1.14,0.14,0.11))
a=lambda a_,b: agc(vox.prep(c(A,a_,b),1.1,0.16,0.12))
j=lambda x,a_=0,b=None: agc(vox.prep(c(x,a_,b),1.0,0.3,0.2))
out=agc(vox.load('ep21n/L10.wav'), maxg=2.5)
seq=[[('jp',j(C1)),('jp',j(C2)),('jp',j(HAI,0,1.2)),y(0,10.0)],[a(0,7.6)],[y(10.6,16.0)],[('jp',j(DOZO,0,.8)),('jp',j(V,0,9.7))],[y(16.9,19.7),('jp',j(Y,20.2,23.4))],[('jp',j(V,9.8,None))],[y(24.4,None)],[a(8.6,None)]]
print(vox.build('ep24n',seq,out))
