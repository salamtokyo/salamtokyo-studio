// Personnages 3D articulés, construits d'après une fiche (mêmes proportions que les personnages 2D). style : 3d, argile, anime.
import * as T from 'three';
const V=(x,y,z)=>new T.Vector3(x,y,z),UP=V(0,1,0),L=(a,b,t)=>a+(b-a)*t,E=t=>{t=Math.max(0,Math.min(1,t));return t*t*(3-2*t)};
const cache=new Map();
export function matiere(style){
 const deg=(()=>{const t=new T.DataTexture(new Uint8Array([120,120,120,255,205,205,205,255,255,255,255,255]),3,1);t.needsUpdate=true;t.minFilter=t.magFilter=T.NearestFilter;return t})();
 let bosse=null;if(style==='argile'){const n=128,d=new Uint8Array(n*n*4);for(let y=0;y<n;y++)for(let x=0;x<n;x++){const v=128+50*Math.sin(x*.21+3*Math.sin(y*.09))*Math.sin(y*.17+2*Math.sin(x*.07))+30*(Math.random()-.5);d.set([v,v,v,255],(y*n+x)*4)}bosse=new T.DataTexture(d,n,n);bosse.wrapS=bosse.wrapT=T.RepeatWrapping;bosse.repeat.set(2,2);bosse.needsUpdate=true}
 return (c,o={})=>{const k=style+c+JSON.stringify(o);if(!cache.has(k))cache.set(k,style==='anime'?new T.MeshToonMaterial({color:c,gradientMap:deg}):new T.MeshStandardMaterial({color:c,roughness:style==='argile'?.95:.62,...(bosse?{bumpMap:bosse,bumpScale:1.6}:{}),...o}));return cache.get(k)}
}
const trait=new T.MeshBasicMaterial({color:'#1d1518',side:T.BackSide});trait.onBeforeCompile=s=>{s.vertexShader=s.vertexShader.replace('#include <begin_vertex>','vec3 transformed=position+normalize(normal)*.0075;')};
const EXPR={open:1,lookx:0,looky:0,happy:0,wide:0,brow:0,tilt:0,smile:.5,mouth:0,blush:.35,wink:0,sweat:0};
function visage(g,W,e,f){ // dessin du visage dans un carré W, centre = nez
 const anime=f.style==='anime',u=W/100,x=n=>(50+n)*u,y=n=>(46+n)*u;g.clearRect(0,0,W,W);g.lineCap='round';const ink=f.encre||'#1E1A17';
 const ex=f.femme?13.5:15;
 g.fillStyle='rgba(224,110,95,'+(.42*e.blush)+')';for(const s of[-1,1]){g.beginPath();g.ellipse(x(s*(ex+9)),y(13),6.5*u,(anime?3.6:6)*u,0,0,7);g.fill()}
 for(const s of[-1,1]){const cx=x(s*ex),cy=y(0),lx=e.lookx*2.6*u,ly=e.looky*2.2*u,joie=e.happy>.5||(s===1&&e.wink>.5);g.strokeStyle=ink;
  if(joie){g.lineWidth=(anime?3:3.8)*u;g.beginPath();g.moveTo(cx-6.5*u,cy+2*u);g.quadraticCurveTo(cx,cy-6.5*u,cx+6.5*u,cy+2*u);g.stroke()}
  else if(anime){const o=Math.max(.05,Math.min(1.15,e.open*(e.wide>.5?1.2:1))),h=9.5*u*o;g.save();g.beginPath();g.ellipse(cx,cy,7*u,h,0,0,7);g.fillStyle='#fff';g.fill();g.clip();const q=g.createLinearGradient(0,cy-h,0,cy+h);q.addColorStop(0,f.iris2||'#2a1a14');q.addColorStop(1,f.iris||'#9a6038');g.fillStyle=q;const r=e.wide>.5?.62:1;g.beginPath();g.ellipse(cx+lx,cy+ly+.6*u,5.6*u*r,8.4*u*r,0,0,7);g.fill();g.fillStyle='#120c0a';g.beginPath();g.ellipse(cx+lx,cy+ly+.4*u,2.7*u*r,4.4*u*r,0,0,7);g.fill();g.fillStyle='#fff';g.beginPath();g.ellipse(cx+lx-2*u,cy+ly-3.2*u,1.9*u,2.4*u,0,0,7);g.fill();g.beginPath();g.arc(cx+lx+2.2*u,cy+ly+3*u,.95*u,0,7);g.fill();g.restore();g.lineWidth=2.9*u;g.beginPath();g.moveTo(cx-s*7*u*-1,cy-h*.55);g.quadraticCurveTo(cx,cy-h*1.28,cx+(s>0?-7:7)*u*-1*-1,cy-h*.5);g.stroke();g.beginPath();g.moveTo(cx-7.4*u,cy-h*.35);g.quadraticCurveTo(cx,cy-h*1.4,cx+7.4*u,cy-h*.35);g.stroke();if(f.femme){g.lineWidth=1.8*u;g.beginPath();g.moveTo(cx+s*7*u,cy-h*.45);g.lineTo(cx+s*9.8*u,cy-h*.85);g.stroke()}}
  else if(e.wide>.5){g.fillStyle='#fff';g.lineWidth=2*u;g.beginPath();g.arc(cx,cy,7*u,0,7);g.fill();g.stroke();g.fillStyle=ink;g.beginPath();g.arc(cx+lx*.8,cy+ly*.8,2.8*u,0,7);g.fill()}
  else{const ry=Math.max(.6,5.2*Math.min(1.2,e.open))*u;g.fillStyle=ink;g.beginPath();g.ellipse(cx+lx,cy+ly,4.8*u,ry,0,0,7);g.fill();if(e.open>.6){g.fillStyle='rgba(255,255,255,.9)';g.beginPath();g.arc(cx+lx+1.5*u,cy+ly-1.8*u,1.4*u,0,7);g.fill()}if(e.open<.8){g.lineWidth=2.4*u;g.beginPath();g.moveTo(cx-6*u,cy-ry);g.lineTo(cx+6*u,cy-ry);g.stroke()}}
  const b=y(-15)-(e.brow*6+(anime?1.5:0))*u,bi=b-e.tilt*5*u,bo=b+e.tilt*2*u;g.strokeStyle=f.sourcils||ink;g.lineWidth=(anime?2.2:f.femme?3:4)*u;g.beginPath();g.moveTo(cx-s*7*u,bi);g.quadraticCurveTo(cx,b-3.5*u,cx+s*7.5*u,bo);g.stroke()}
 if(anime){g.fillStyle='rgba(120,60,45,.55)';g.beginPath();g.arc(x(0),y(9.5),.9*u,0,7);g.fill()}
 const my=y(20),w=(anime?7:10.5)*(1+.15*e.smile)*u,o=e.mouth;g.strokeStyle=g.fillStyle=f.levres||'#7A3B2E';
 if(o<.08){const c=my-e.smile*3*u;g.lineWidth=(anime?2.1:3.4)*u;g.beginPath();g.moveTo(x(0)-w,c);g.quadraticCurveTo(x(0),my+e.smile*8*u,x(0)+w,c);g.stroke()}
 else{const top=my-e.smile*2*u,b=my+(2+o*11+Math.max(0,e.smile)*2)*u;g.beginPath();g.moveTo(x(0)-w,top);g.quadraticCurveTo(x(0),top+(1-e.smile)*1.5*u,x(0)+w,top);g.quadraticCurveTo(x(0),2*b-top,x(0)-w,top);g.save();g.fill();g.clip();if(e.smile>.4){g.fillStyle='#fff';g.fillRect(x(0)-w,top-2*u,2*w,(2.4+o*1.5)*u)}g.fillStyle='#E07A7A';g.beginPath();g.ellipse(x(0),b+1*u,w*.6,(2+o*3)*u,0,0,7);g.fill();g.restore()}
 if(f.barbe){}
 if(e.sweat>.5){g.fillStyle='#8fd0f5';g.beginPath();g.ellipse(x(33),y(-16),2.6*u,4.4*u,.2,0,7);g.fill()}}
export function perso(f,style,M){
 const u=(f.taille||1.7)/352,G=new T.Group(),anime=style==='anime',mesh=(g,m,p,contour=true)=>{const k=new T.Mesh(g,m);k.castShadow=true;p.add(k);if(anime&&contour)k.add(new T.Mesh(g,trait));return k};
 const sph=(r,m,p,x=0,y=0,z=0,sx=1,sy=1,sz=1)=>{const k=mesh(new T.SphereGeometry(r*u,36,26),m,p);k.position.set(x*u,y*u,z*u);k.scale.set(sx,sy,sz);return k};
 const peau=M(f.peau||'#E6B896'),haut=M(f.haut||'#5A7DB5'),bas=M(f.bas||'#2B2F3A'),soulier=M(f.chaussures||'#F4F1EA'),chev=M(f.cheveux||'#1E1A17',{roughness:.5});
 const robot=f.modele==='robot',bete=['chat','renard'].includes(f.modele),pelage=bete?M(f.peau||(f.modele==='renard'?'#E8863A':'#F2A65A')):robot?M(f.peau||'#C9D3DC',{metalness:.35,roughness:.35}):peau;
 const os=(r1,r2)=>{const m=[mesh(new T.CylinderGeometry(1,1,1,18,1),haut,G),mesh(new T.SphereGeometry(1,18,14),haut,G)];return (a,b,mat)=>{const d=b.clone().sub(a),l=Math.max(1e-4,d.length());m[0].position.copy(a).addScaledVector(d,.5);m[0].quaternion.setFromUnitVectors(UP,d.normalize());m[0].scale.set(r1*u,l,r1*u);m[1].position.copy(b);m[1].scale.setScalar(r2*u);if(mat)m[0].material=m[1].material=mat}};
 const buste=new T.Group();G.add(buste);
 const T1=mesh(new T.CapsuleGeometry(33*u,60*u,10,28),haut,buste);T1.position.y=58*u;T1.scale.set(1.12,1,.78);const jupe=f.robe||f.modele==='amira';if(jupe){const j=mesh(new T.CylinderGeometry(35*u,43*u,78*u,30),haut,buste);j.position.y=6*u;j.scale.z=.8}
 if(f.interieur){const p=mesh(new T.CapsuleGeometry(33.4*u,60*u,8,24,),M(f.interieur),buste,false);p.position.set(0,58*u,2.2*u);p.scale.set(.42,1,.78)}
 if(f.cravate){const c=mesh(new T.ConeGeometry(6*u,52*u,4),M(f.cravate),buste,false);c.position.set(0,64*u,28*u);c.scale.z=.3}
 if(f.tablier){const a=mesh(new T.CylinderGeometry(35*u,40*u,92*u,30,1,true,-1.05,2.1),M(f.tablier,{side:T.DoubleSide}),buste,false);a.position.set(0,32*u,1.5*u);a.scale.z=.86}
 if(f.sac){const n=[];for(let k=0;k<20;k++){const w=k/20*6.2832;n.push(V((-.5*Math.cos(w)*66)*u,(62+.8*Math.cos(w)*62)*u,Math.sin(w)*30*u))}mesh(new T.TubeGeometry(new T.CatmullRomCurve3(n,true),60,3*u,8,true),M(f.sac),buste,false);const b=sph(15,M(f.sac),buste,30,8,27,1.25,.95,.5)}
 const tete=new T.Group();G.add(tete);const cou=mesh(new T.CylinderGeometry(11*u,12*u,26*u,16),pelage,tete,false);cou.position.y=-42*u;
 if(robot){const b=mesh(new T.BoxGeometry(78*u,66*u,62*u,2,2,2),pelage,tete);const a=mesh(new T.CylinderGeometry(2*u,2*u,24*u,8),M('#5c6670'),tete);a.position.y=44*u;sph(6,M('#ff5a4d',{emissive:'#ff3a2a',emissiveIntensity:.6}),tete,0,58,0)}
 else sph(40,pelage,tete);
 if(!robot&&!bete&&!f.hijab)for(const s of[-1,1])sph(8,peau,tete,s*40,-2,0,.7,1,.8);
 if(bete){for(const s of[-1,1]){const o=mesh(new T.ConeGeometry(15*u,34*u,4),pelage,tete);o.position.set(s*25*u,40*u,0);o.rotation.z=-s*.32;const i=mesh(new T.ConeGeometry(8*u,20*u,4),M('#F7C9C0'),tete,false);i.position.set(s*24.5*u,37*u,6*u);i.rotation.z=-s*.32}sph(17,M('#FFF6E9'),tete,0,-15,29,1.2,.8,.7);const q=new T.CatmullRomCurve3([V(0,20,-26),V(0,0,-70),V(26,40,-92),V(18,96,-84)].map(p=>p.multiplyScalar(u)));const k=mesh(new T.TubeGeometry(q,20,(f.modele==='renard'?11:6.5)*u,12),pelage,buste);sph(f.modele==='renard'?14:7,f.modele==='renard'?M('#FFF6E9'):pelage,buste,18,98,-84)}
 const coupe=f.hijab?'':robot||bete?'':f.coupe||'court';
 if(f.hijab){const h=M(f.hijab,{roughness:.85});sph(46,h,tete,0,2.5,-9.5,1,1.04,1);const d=mesh(new T.CylinderGeometry(30*u,47*u,48*u,32,1),h,tete);d.position.set(0,-46*u,-3*u);d.scale.z=.82;const t=mesh(new T.TorusGeometry(33.5*u,5.5*u,12,40),h,tete,false);t.position.set(0,0,20*u);t.scale.y=1.06}
 if(coupe&&coupe!=='chauve'){sph(43,chev,tete,0,7,-8,1.01,1,.98);const fr=mesh(new T.SphereGeometry(42.5*u,30,16,0,Math.PI*2,0,.95),chev,tete);fr.position.set(0,2.5*u,1.5*u);fr.rotation.x=.12;
  if(coupe==='bob'||coupe==='long'){const n=coupe==='long'?86:42,b=mesh(new T.CylinderGeometry(43*u,(coupe==='long'?38:45)*u,n*u,30,1,false,Math.PI*.42+0,Math.PI*1.16),chev,tete);b.position.set(0,(-n/2+6)*u,-5*u)}
  if(coupe==='chignon')sph(17,chev,tete,0,52,-10);if(coupe==='queue'){const q=sph(13,chev,tete,0,16,-54,1,1.1,1);sph(12,chev,tete,0,-14,-62,1,2.6,.9)}
  if(coupe==='pics')for(let k=0;k<9;k++){const a=k/9*6.28,p=mesh(new T.ConeGeometry(12*u,34*u,6),chev,tete);p.position.set(Math.cos(a)*24*u,(38+6*(k%2))*u,(Math.sin(a)*22-6)*u);p.rotation.set(Math.sin(a)*.7,0,-Math.cos(a)*.8)}}
 if(f.barbe){const b=sph(31,M(f.barbe===true?f.cheveux||'#1E1A17':f.barbe),tete,0,-19,7,1,.84,.98)}
 if(f.couvre){const c=M(f.couvre_couleur||'#F4F1EA');if(f.couvre==='kufi'){const k=mesh(new T.CylinderGeometry(36*u,40*u,24*u,30),c,tete);k.position.set(0,32*u,-5*u)}else{sph(44,c,tete,0,19,-7,1,.76,1);if(f.couvre==='casquette'){const v=mesh(new T.CylinderGeometry(30*u,30*u,4*u,26,1,false,-1.57,3.14),c,tete);v.position.set(0,25*u,24*u);v.scale.z=1.1}}}
 if(f.lunettes)for(const s of[-1,1]){const l=mesh(new T.TorusGeometry(10.5*u,1.6*u,8,26),M('#1E1A17'),tete,false);l.position.set(s*15*u,0,41*u);l.rotation.y=s*.2}
 const cv=document.createElement('canvas');cv.width=cv.height=384;const gx=cv.getContext('2d'),tx=new T.CanvasTexture(cv);tx.colorSpace=T.SRGBColorSpace;const ph=1.62,fg=robot?new T.PlaneGeometry(70*u,70*u):new T.SphereGeometry(40.9*u,30,30,Math.PI/2-ph/2,ph,Math.PI/2-ph/2,ph);const F=new T.Mesh(fg,new T.MeshBasicMaterial({map:tx,transparent:true,depthWrite:false,polygonOffset:true,polygonOffsetFactor:-4}));if(robot)F.position.z=31.6*u;if(f.barbe)F.position.z=1.2*u;if(f.modele==='renard'||f.modele==='chat')F.position.z=1.5*u;F.renderOrder=3;tete.add(F);
 const fv={style,femme:!!(f.hijab||f.femme||['bob','long','queue'].includes(f.coupe)),encre:robot?'#12303f':f.encre,levres:f.levres,sourcils:f.sourcils||(f.cheveux&&f.cheveux!=='#1E1A17'?f.cheveux:null),iris:f.iris,iris2:f.iris2};
 const bas_=M('#DDD6C8');const bras=[-1,1].map(s=>({s,a:os(11.5,11),b:os(10.5,1),m:sph(11.5,pelage,G)})),jambes=[-1,1].map(s=>({s,a:os(jupe?12:15,13),b:os(jupe?11:13,1),p:mesh(new T.CapsuleGeometry(10*u,18*u,8,16),soulier,G)}));
 const main=new T.Group();G.add(main);let vis='';const ombre=new T.Mesh(new T.CircleGeometry(62*u,30),new T.MeshBasicMaterial({color:'#000',transparent:true,opacity:.2,depthWrite:false}));ombre.rotation.x=-Math.PI/2;ombre.position.y=.004;G.add(ombre);
 const ik=(A,B,l1,l2,h)=>{const d=B.clone().sub(A),D=Math.min(d.length(),(l1+l2)*.999),n=d.normalize(),x=(l1*l1-l2*l2+D*D)/(2*D),y=Math.sqrt(Math.max(0,l1*l1-x*x)),o=h.clone().addScaledVector(n,-h.dot(n)).normalize();return [A.clone().addScaledVector(n,x).addScaledVector(o,y),A.clone().addScaledVector(n,D)]};
 let objet='',sprite=null;
 G.userData.maj=(q,tex)=>{ // q : x,z,y,ry,t,geste,u (temps depuis le début du geste),v (temps avant la fin),parle,bouche,e (expression),objet,marche
  const t=q.t+(q.ph||0),n=(p,f=1)=>Math.sin(t*1.3*f+p)*.6+Math.sin(t*2.9*f+p*1.7)*.3,g=q.geste||'',i=E(q.u*3.5)*E((q.v??9)*3.5),m=q.bouche||0,assis=q.assis?1:0;
  G.position.set(q.x,(q.y||0),q.z);G.rotation.y=q.ry||0;let sautille=0,pen=.02*n(1),inc=0;if(g==='saute')sautille=Math.abs(Math.sin(q.u*7))*48;if(g==='danse'){sautille=Math.abs(Math.sin(t*6))*10;pen=.16*Math.sin(t*6)}if(g==='court'||g==='marche'||q.marche)sautille=Math.abs(Math.sin(t*(g==='court'?13:8)))*6;if(g==='salue_bas')inc=.75*i;if(g==='pleure')inc=.22;if(g==='rit')pen+=.05*Math.sin(t*16);
  const H=(assis?74:136)+sautille;buste.position.set(0,H*u,0);buste.rotation.set(inc,0,pen);const bp=(x,y,z)=>V(x*u,y*u,z*u).applyEuler(buste.rotation).add(buste.position);
  tete.position.copy(bp(0,160,2+(jupe?0:0)));tete.rotation.set(inc*.9+(g==='pense'?-.12:0)+.03*n(3)+(q.tx||0)-.05*m,(q.ty||0)+(g==='refuse'?.45*Math.sin(t*9)*i:0),pen*.6+.04*n(2)+.03*m*Math.sin(t*8));
  const ep=s=>bp(s*(jupe?43:46),102,0),repos=s=>bp(s*60,8+3*n(s),6),pt=(x,y,z)=>bp(x,y,z);const C=[repos(-1),repos(1)];
  const geste=(a,b)=>{if(a)C[0].lerp(a,i);if(b)C[1].lerp(b,i)};
  if(q.parle&&(!g||g==='parle'))geste(pt(-44+10*Math.sin(t*5),62+16*Math.sin(t*6.1),44),pt(40+12*Math.sin(t*4.4+1),70+18*Math.sin(t*5.3+2),46));
  if(g==='salue')geste(null,pt(66+16*Math.sin(t*11),176,20));if(g==='pointe')geste(null,pt(40,118,96));if(g==='montre'||g==='donne')geste(null,pt(g==='donne'?10:34,112,g==='donne'?88:64));if(g==='tient')geste(null,pt(26,62,48));
  if(g==='mange'||g==='boit')geste(null,pt(10,128+4*Math.sin(t*10),44));if(g==='telephone')geste(null,pt(40,150,14));if(g==='photo')geste(pt(-16,138,58),pt(16,138,58));if(g==='pense')geste(null,pt(14,118,40));if(g==='priere')geste(pt(-13,96,52),pt(13,96,52));if(g==='bras_croises')geste(pt(28,74,40),pt(-28,82,42));if(g==='victoire')geste(pt(-62,196,10),pt(62,196,10));if(g==='facepalm')geste(null,pt(6,158,44));if(g==='danse')geste(pt(-58,120+50*Math.sin(t*6),30),pt(58,120-50*Math.sin(t*6),30));if(g==='pleure')geste(pt(-14,146,42),pt(14,146,42));if(g==='effraye')geste(pt(-36,146,34),pt(36,146,34));if(g==='hausse')geste(pt(-70,92,30),pt(70,92,30));if(g==='applaudit'){const d=8+14*Math.abs(Math.sin(t*12));geste(pt(-d,100,56),pt(d,100,56))}
  if(q.tenu&&!['salue','victoire','danse'].includes(g)&&!i)C[1].copy(pt(26,62,48));if(q.tenu&&(!g||g==='parle'))C[1].copy(pt(26,64+3*n(1),48));
  const pas=t*(g==='court'?13:8),w=(q.marche||g==='marche'||g==='court')?(g==='court'?1.5:1):0;
  bras.forEach((b,k)=>{const s=b.s,A=ep(s);if(w&&k===0||w&&!q.tenu)C[k].add(V(0,8*u*w,-s*Math.sin(pas)*30*u*w));const[c,z]=ik(A,C[k],48*u,54*u,V(s*.55,-1,-.5));b.a(A,c);b.b(c,z);b.m.position.copy(z)});
  jambes.forEach(j=>{const s=j.s,A=bp(s*17,-6,0),k=w?Math.sin(pas+(s>0?Math.PI:0)):0;let B=V(s*(assis?20:19)*u,(12+Math.max(0,k)*16*w)*u+(g==='saute'?sautille*u:0),(assis?58:k*34*w)*u);const[c,z]=ik(A,B,64*u,64*u,V(s*.12,.1,1));j.a(A,c,jupe&&!f.bas?haut:bas);j.b(c,z,bas);j.p.position.set(B.x,B.y-2*u,B.z+8*u);j.p.rotation.x=Math.PI/2;j.p.scale.setScalar(q.chaussettes?.82:1);j.p.material=q.chaussettes?bas_:soulier});
  ombre.position.y=.004-(q.y||0);
  const e={...EXPR,...q.e,mouth:Math.max(q.e?.mouth||0,m)},cl=JSON.stringify([e.open,e.lookx,e.looky,e.happy,e.wide,e.brow,e.tilt,e.smile,e.mouth,e.blush,e.wink,e.sweat].map(v=>Math.round((+v||0)*16)));if(cl!==vis){visage(gx,384,e,fv);tx.needsUpdate=true;vis=cl}
  const ob=q.objet&&(q.tenu||['montre','donne','mange','boit','tient','telephone','photo'].includes(g))?q.objet:'';if(ob!==objet){main.clear();sprite=null;if(ob&&tex[ob]){sprite=new T.Sprite(new T.SpriteMaterial({map:tex[ob]}));main.add(sprite)}objet=ob}
  if(sprite){const k=(q.og||.24)*(g==='montre'?1.35:1);sprite.scale.set(k,k,1);main.position.copy(C[1]).add(V(0,.09,.05));if(g==='photo')main.position.copy(C[0]).lerp(C[1],.5)}
  bras[1].m.renderOrder=1};
 return G}
