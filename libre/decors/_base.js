// Petits outils partagés par les décors. Aucune marque, aucun logo : tous les textes sont génériques.
export const base=({T,s,r,M,add,B,RB,tex,spot})=>{
 const jp=(z,w=900)=>`${w} ${z}px "Noto Sans CJK JP",sans-serif`,lum=(t,o={})=>new T.MeshBasicMaterial({map:t,toneMapped:false,...o}),uni=(c,o={})=>new T.MeshBasicMaterial({color:c,...o});
 const ciel=st=>{s.background=tex(16,512,g=>{const q=g.createLinearGradient(0,0,0,512);st.forEach((c,i)=>q.addColorStop(i/(st.length-1),c));g.fillStyle=q;g.fillRect(0,0,16,512)})};
 const plan=(w,h,m,x,y,z,rx=0,ry=0,p=s)=>{const k=add(new T.PlaneGeometry(w,h),m,x,y,z,false,p);k.rotation.set(rx,ry,0);return k};
 const sol=(m,w=40,h=50,z=-12)=>plan(w,h,m,0,0,z,-Math.PI/2);
 const cyl=(a,b,h,m,x,y,z,p=s,n=20)=>add(new T.CylinderGeometry(a,b,h,n),m,x,y,z,true,p),bou=(q,m,x,y,z,p=s)=>add(new T.SphereGeometry(q,20,16),m,x,y,z,true,p);
 // panneau lumineux : lignes de texte [texte, taille, couleur]
 const panneau=(w,h,l,x,y,z,{fond='#1b1d22',ry=0,bord=null,aligne='center',ep=.05,p=s}={})=>{const W=Math.round(w*300),H=Math.round(h*300),t=tex(W,H,g=>{g.fillStyle=fond;g.fillRect(0,0,W,H);if(bord){g.strokeStyle=bord;g.lineWidth=10;g.strokeRect(5,5,W-10,H-10)}const tot=l.reduce((a,k)=>a+k[1]*1.25,0);let Y=(H-tot)/2;for(const[k,z,c]of l){g.font=jp(z);g.fillStyle=c||'#fff';g.textAlign=aligne;g.textBaseline='middle';g.fillText(k,aligne==='center'?W/2:24,Y+z*.62);Y+=z*1.25}});
  const G=new T.Group();G.position.set(x,y,z);G.rotation.y=ry;p.add(G);if(ep)add(new T.BoxGeometry(w+.03,h+.03,ep),M('#2a2c31'),0,0,-ep/2-.003,true,G);plan(w,h,lum(t),0,0,.004,0,0,G);return G};
 // passant simple (personne inventée, vue de loin)
 const passant=(x,z,{haut='#3a4a6b',bas='#2b2d36',peau='#e6b896',cheveux='#231a17',jupe=false,valise=null,sac=null,parapluie=null,assis=false,e=1}={},ry=0)=>{
  // figurant en dessin plat, même style que Yusuf et Amira (jamais en volume) ; il se tourne toujours vers la caméra
  const g=new T.Group();g.position.set(x,0,z);g.scale.setScalar(e);s.add(g);const dos=Math.abs(ry)>2.4,cote=Math.abs(ry)>.6&&!dos?Math.sign(ry):0;
  const cv=document.createElement('canvas');cv.width=400;cv.height=800;const c=cv.getContext('2d'),tx=new T.CanvasTexture(cv);tx.colorSpace=T.SRGBColorSpace;tx.anisotropy=4;
  const R=(x,y,w,h,r,f)=>{c.fillStyle=f;c.beginPath();c.roundRect(x,y,w,h,r);c.fill()},P2=(d,f)=>{c.fillStyle=f;c.fill(new Path2D(d))};
  const dessine=ph=>{c.setTransform(2,0,0,2,0,0);c.clearRect(0,0,200,400);const A=ph==null?0:Math.sin(ph)*18,y0=assis?40:0,tr=cote*7;
   c.fillStyle='rgba(0,0,0,.13)';c.beginPath();c.ellipse(100,388,58,8,0,0,7);c.fill();
   if(valise){R(138,300,40,62,8,valise);R(155,272,6,30,3,'#8d939b')}
   const jambe=(hx,a)=>{c.save();c.translate(hx,256);c.rotate(a*Math.PI/180);if(assis){R(-15,-4,30,60+0,8,bas);R(-22,52,44,18,9,'#2a2420')}else{R(-15,-4,30,116,8,bas);R(-26+(cote*6),104,44,20,10,'#2a2420')}c.restore()};
   if(!assis||true){jambe(84,A);jambe(116,-A)}
   c.save();c.translate(0,y0);
   if(jupe)P2('M70 236 L130 236 L142 300 L58 300 Z',haut);
   R(62,136,76,126,26,haut);
   const bras=(sx,a)=>{c.save();c.translate(sx,150);c.rotate(a*Math.PI/180);R(-11,-4,22,104,11,haut);c.fillStyle=peau;c.beginPath();c.arc(0,102,11,0,7);c.fill();c.restore()};
   bras(51,(assis?20:8)-A*.7);bras(149,-(assis?20:8)+A*.7);
   if(sac&&!dos)R(108,196,40,28,11,sac);if(sac&&dos)R(68,150,64,70,18,sac);
   R(88,116,24,26,8,peau);c.fillStyle=peau;c.beginPath();c.arc(60+tr*.5,94,8,0,7);c.arc(140+tr*.5,94,8,0,7);c.fill();c.beginPath();c.arc(100,92,40,0,7);c.fill();
   if(dos){c.fillStyle=cheveux;c.beginPath();c.arc(100,90,41,0,7);c.fill();if(jupe)P2('M58 96 Q56 130 66 132 L134 132 Q144 130 142 96 Z',cheveux)}
   else{c.save();c.translate(tr,0);
    P2(jupe?'M56 124 C48 70 62 44 100 42 C138 44 152 70 144 124 L132 124 C134 98 128 82 118 74 C102 80 84 80 70 74 C66 88 66 106 68 124 Z':'M60 86 C56 50 80 38 100 38 C122 38 146 50 140 86 C136 70 124 62 100 62 C78 62 64 70 60 86 Z',cheveux);
    c.fillStyle='#1E1A17';c.beginPath();c.ellipse(85,94,4.5,4.6,0,0,7);c.ellipse(115,94,4.5,4.6,0,0,7);c.fill();
    c.strokeStyle='#7A3B2E';c.lineWidth=3.5;c.lineCap='round';c.beginPath();c.moveTo(91,111);c.quadraticCurveTo(100,117,109,111);c.stroke();
    c.fillStyle='rgba(224,122,95,.3)';c.beginPath();c.arc(75,106,6,0,7);c.arc(125,106,6,0,7);c.fill();c.restore()}
   c.restore();
   if(parapluie){c.strokeStyle='#5b5f66';c.lineWidth=4;c.beginPath();c.moveTo(150,250);c.lineTo(150,30);c.stroke();P2('M60 40 Q150 -40 240 40 Q218 28 195 40 Q172 28 150 40 Q128 28 105 40 Q82 28 60 40Z',parapluie)}
   tx.needsUpdate=true};
  dessine(null);
  const k=400/352*1.7,m=new T.Mesh(new T.PlaneGeometry(k/2,k),new T.MeshBasicMaterial({map:tx,transparent:true,alphaTest:.4,toneMapped:false,side:T.DoubleSide}));m.position.y=(200-12)/352*1.7*(assis?1:1)-(assis?.0:0);g.add(m);
  const v=new T.Vector3();m.onBeforeRender=(rr,sc,cm)=>{g.getWorldPosition(v);m.rotation.y=Math.atan2(cm.position.x-v.x,cm.position.z-v.z);m.updateMatrixWorld()};
  g.userData.marche=(t,vv=1)=>{dessine(t*6*vv);g.position.y=Math.abs(Math.cos(t*6*vv))*.02};return g};
 const facade=(w,h,d,c,x,z,{nuit=false,n=0,ry=0}={})=>{const W=256,H=Math.round(256*h/w/2)*2,nx=Math.max(3,Math.round(w*1.6)),ny=Math.max(4,Math.round(h*1.1)),pw=W/nx,ph=H/ny,t=tex(W,H,g=>{g.fillStyle=c;g.fillRect(0,0,W,H);for(let i=0;i<nx;i++)for(let j=0;j<ny;j++){const v=(i*7+j*13+n*5)%11;g.fillStyle=nuit?(v<5?['#ffe7a8','#ffd98a','#cfe4ff','#fff3cf','#ffc978'][v]:'#161b36'):['#9fc3da','#b9d6e6','#86aec8'][v%3];g.fillRect(i*pw+pw*.18,j*ph+ph*.2,pw*.64,ph*.58)}});const m=add(new T.BoxGeometry(w,h,d),nuit?new T.MeshStandardMaterial({map:t,emissive:'#fff',emissiveMap:t,emissiveIntensity:.55,roughness:.8}):new T.MeshStandardMaterial({map:t,roughness:.6}),x,h/2,z);m.rotation.y=ry;return m};
 const plante=(x,z,e=1,pot='#e8e3da')=>{const g=new T.Group();g.position.set(x,0,z);g.scale.setScalar(e);s.add(g);cyl(.2,.15,.34,M(pot),0,.17,0,g);for(let i=0;i<16;i++){const a=i*2.4,f=add(new T.SphereGeometry(.24,10,8),M(['#4f8e58','#6aaa67','#3f7a4c'][i%3]),Math.cos(a)*.13,.55+(i%5)*.14,Math.sin(a)*.13,true,g);f.scale.set(.32,1.1,.14);f.rotation.set(Math.sin(a)*.55,-a,Math.cos(a)*-.55)}return g};
 const soleil=(c,i,x,y,z,d=9)=>{const l=new T.DirectionalLight(c,i);l.position.set(x,y,z);l.castShadow=true;l.shadow.mapSize.set(2048,2048);Object.assign(l.shadow.camera,{left:-d,right:d,top:d,bottom:-d});l.shadow.bias=-.0006;l.shadow.normalBias=.02;s.add(l);return l};
 const point=(c,i,x,y,z,d=8)=>{const l=new T.PointLight(c,i,d,1.5);l.position.set(x,y,z);s.add(l);return l};
 const hemi=(a,b,i)=>s.add(new T.HemisphereLight(a,b,i));
 return {jp,lum,uni,ciel,plan,sol,cyl,bou,panneau,passant,facade,plante,soleil,point,hemi}};
