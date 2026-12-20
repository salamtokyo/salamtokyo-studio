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
L=lambda f: vox.load('t23/'+f+'.wav'); Y=L('y'); A=L('a'); V=L('v'); C1=L('c1'); C2=L('c2'); HAI=L('hai'); DOZO=L('dozo')
c=lambda y,a,b: y[int(a*SR):int(b*SR) if b else None]
y=lambda a,b: agc(vox.prep(c(Y,a,b),1.14,0.14,0.11))
a=lambda a_,b: agc(vox.prep(c(A,a_,b),1.1,0.16,0.12))
j=lambda x,a_=0,b=None: agc(vox.prep(c(x,a_,b),1.0,0.3,0.2))
out=agc(vox.load('ep21n/L10.wav'), maxg=2.5)
seq=[[('jp',j(C1)),('jp',j(C2)),('jp',j(HAI,0,1.2)),y(0,7.6)],[a(0,3.2)],[y(8.0,12.5)],[('jp',j(DOZO,0,.8)),('jp',j(V,0,6.9))],[y(12.7,15.2),('jp',j(Y,15.6,18.2))],[('jp',j(V,7.1,None))],[y(18.4,25.3)],[a(3.6,8.5)]]
print(vox.build('ep23n2',seq,out))
