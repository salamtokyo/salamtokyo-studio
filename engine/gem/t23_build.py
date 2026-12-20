import sys; sys.path.insert(0,'/home/claude/gem')
import vox
L=lambda f: vox.load('t23/'+f+'.wav'); Y=L('y'); A=L('a'); V=L('v'); C1=L('c1'); C2=L('c2'); SR=vox.SR
c=lambda y,a,b: y[int(a*SR):int(b*SR) if b else None]
y=lambda a,b: vox.prep(c(Y,a,b),1.14,0.14,0.11)
a=lambda a_,b: vox.prep(c(A,a_,b),1.1,0.16,0.12)
j=lambda x,a_=0,b=None: vox.prep(c(x,a_,b),1.0,0.3,0.2)
out=vox.load('ep21n/L10.wav')
seq=[[('jp',j(C1)),('jp',j(C2)),y(0,7.6)],[a(0,3.2)],[y(8.0,12.5)],[('jp',j(V,0,6.9))],[y(12.7,15.2),('jp',j(Y,15.6,18.2))],[('jp',j(V,7.1,None))],[y(18.4,25.3)],[a(3.6,8.5)]]
print(vox.build('ep23n',seq,out))
