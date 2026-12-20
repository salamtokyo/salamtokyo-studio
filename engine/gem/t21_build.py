import sys; sys.path.insert(0,'/home/claude/gem')
import vox
Y=vox.load('t21/y.wav'); A=vox.load('t21/a.wav'); J=vox.load('t21/jp.wav'); SR=vox.SR
c=lambda y,a,b: y[int(a*SR):int(b*SR) if b else None]
y=lambda a,b: vox.prep(c(Y,a,b),1.16,0.12,0.1)
a=lambda a_,b: vox.prep(c(A,a_,b),1.12,0.14,0.11)
jp=vox.prep(J,1.0,0.3,0.25)
out=vox.prep(c(A,33.7,None),1.04,0.26,0.22)
import numpy as np
yy=lambda *r: vox.prep(np.concatenate([c(Y,a,b) for a,b in r]),1.16,0.12,0.1)
print(vox.build('ep21n',[[yy((0,5.35),(7.95,10.69))],[a(0,2.25)],[y(11.3,16.35)],[a(6.49,19.4)],
   [yy((17.2,18.6),(23.6,26.94)),vox.Z(.3),y(27.8,30.01),('jp',jp)],[a(20.4,22.8)],[y(31.95,43.47)],[a(26.4,30.7)]], out))
