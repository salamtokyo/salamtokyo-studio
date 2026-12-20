import sys; sys.path.insert(0,'/home/claude/gem')
import vox
Y=vox.load('t22/y.wav'); A=vox.load('t22/a.wav'); J=vox.load('t22/jp.wav'); SR=vox.SR
c=lambda y,a,b: y[int(a*SR):int(b*SR) if b else None]
y=lambda a,b: vox.prep(c(Y,a,b),1.14,0.14,0.11)
a=lambda a_,b: vox.prep(c(A,a_,b),1.1,0.16,0.12)
jp=vox.prep(J,1.0,0.3,0.25)
out=vox.load('ep21n/L10.wav')
print(vox.build('ep22n',[[y(0,10.4)],[a(0,2.9)],[y(11.1,14.8)],[a(9.4,19.1)],[('jp',jp),y(15.6,20.3)],[a(20.2,24.9)],[y(20.5,32.3)],[a(30.0,34.2)]], out))
