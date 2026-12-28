export default ({T,s,r,M,add,B,RB,tex,spot})=>{
 s.background=new T.Color('#f6f3ea');r.toneMappingExposure=1.28;
 s.add(new T.HemisphereLight('#ffffff','#d8d0c0',1.85));
 const jp='900 %px "Noto Sans CJK JP",sans-serif';
 const ec=(t,f,c,w=512,h=128,z=80)=>tex(w,h,g=>{g.fillStyle=f;g.fillRect(0,0,w,h);g.fillStyle=c;g.font=jp.replace('%',z);g.textAlign='center';g.textBaseline='middle';g.fillText(t,w/2,h/2)});
 const pan=(w,h,t,x,y,z,ry=0,lum=false)=>{const m=add(new T.PlaneGeometry(w,h),lum?new T.MeshBasicMaterial({map:t}):new T.MeshStandardMaterial({map:t,roughness:.55}),x,y,z,false);m.rotation.y=ry;return m};
 // sol
 const sol=tex(512,512,g=>{g.fillStyle='#efe9dc';g.fillRect(0,0,512,512);g.strokeStyle='#d8d0bf';g.lineWidth=3;for(let i=0;i<=512;i+=128){g.strokeRect(i,0,128,512);g.strokeRect(0,i,512,128)}g.fillStyle='rgba(255,220,120,.08)';for(let i=0;i<512;i+=256)for(let j=0;j<512;j+=256)g.fillRect(i+20,j+20,88,88)});
 sol.wrapS=sol.wrapT=T.RepeatWrapping;sol.repeat.set(6,8);
 const fl=add(new T.PlaneGeometry(12,16),new T.MeshStandardMaterial({map:sol,roughness:.35}),0,0,-1,false);fl.rotation.x=-Math.PI/2;
 // murs et plafond
 B(12,4,.1,M('#fff9ef'),0,2,-5.8);B(.1,4,16,M('#fff6e8'),-3.2,2,0);B(.1,4,16,M('#fff6e8'),3.2,2,0);B(12,.1,16,M('#fbfbf7'),0,4,0);
 // bandeau plafond
 pan(7.2,.55,ec('激安　お買い得　いっぱい！','#ffe93a','#d92b2b',2048,160,96),0,3.55,-5.72);
 // néons plafond
 for(const z of[-4.6,-3.2,-1.8,-.4])for(const x of[-1.8,0,1.8]){B(1.5,.05,.22,new T.MeshBasicMaterial({color:'#ffffff'}),x,3.92,z);const g=new T.RectAreaLight?null:null;}
 // faux néons (boîtes lumineuses)
 for(const z of[-4.2,-2.6,-1.0]){B(2.4,.04,.08,new T.MeshBasicMaterial({color:'#f7fbff'}),-.9,3.86,z);B(2.4,.04,.08,new T.MeshBasicMaterial({color:'#f7fbff'}),1.4,3.86,z)}
 // rayons serrés du fond (du sol au plafond)
 const C=['#ff5a5a','#ffd84a','#5fc86a','#5aa7ff','#ff9ad1','#ff8a3d','#9a7bff','#ffffff','#6fe0d8','#ff6fb0'];
 const box=(x,y,z,w,h,d,c)=>RB(w,h,d,.02,M(c,{roughness:.55}),x,y,z);
 const pile=(x0,z0,w,ry=0)=>{
  const g=new T.Group();g.position.set(x0,0,z0);g.rotation.y=ry;s.add(g);
  B(w,3.2,.08,M('#e8e0d0'),0,1.6,-.28,g);
  for(let e=0;e<8;e++){const yy=.22+e*.4;B(w,.035,.55,M('#d9cfbb'),0,yy,0,g);B(w,.05,.02,M(e%2?'#ffdf3a':'#ff5a5a'),0,yy-.16,.28,g);
   const n=Math.max(4,Math.floor(w/.18));for(let j=0;j<n;j++){const h=.16+.1*((j*7+e*3)%4)/3;const c=C[(j*5+e*3)%C.length];if((j+e)%5===0){box(-w/2+.1+j*(w-.2)/(n-1),yy+h/2+.02,.05,.12,h,.12,c)}else{B(.13,h,.1,M(c,{roughness:.6}),-w/2+.1+j*(w-.2)/(n-1),yy+h/2+.02,.06,g)}}
   // petits prix jaunes/rouges
   if(e%2===0){const p=pan(.22,.14,ec(['¥299','¥399','¥199','¥499','¥599'][e%3%5],'#ffe93a','#d30000',128,80,44),-w/2+.22,yy+.1,.29,0,true);p.userData.swing=1;}
  }
  B(w,.08,.62,M('#f0e7d7'),0,3.28,0,g);
  return g;
 };
 pile(-2.45,-5.35,1.3,0); pile(-1.1,-5.35,1.2,0); pile(.2,-5.35,1.2,0); pile(1.5,-5.35,1.2,0); pile(2.75,-5.35,.8,0);
 // rayons latéraux serrés
 pile(-2.95,-3.8,2.2,Math.PI/2); pile(-2.95,-1.6,2.0,Math.PI/2);
 pile(2.95,-3.8,2.2,-Math.PI/2);
 // gondole centrale (allée serrée) fond
 const gond=(x,z,w,ry)=>{
  const g=new T.Group();g.position.set(x,0,z);g.rotation.y=ry;s.add(g);
  B(w,1.85,.08,M('#ece4d6'),0,.95,0,g);
  for(let side=-1;side<=1;side+=2){for(let e=0;e<4;e++){const yy=.25+e*.42;B(w,.03,.38,M('#ddd4c2'),0,yy,side*.2,g);
    for(let j=0;j<w/.2-1;j++){const c=C[(j*3+e*2+(side>0?1:0))%C.length];RB(.15,.18+.07*((j+e)%3),.1,.015,M(c),-w/2+.15+j*.2,yy+.12+(.035*((j+e)%3)),side*.2,g)}
    if(e===2){const p=pan(.32,.18,ec(side>0?'人気!':'お得!','#ff3b2f','#fff53a',160,90,54),0,yy+.18,side*.41,side>0?0:Math.PI,true);p.userData.swing=1;}
  }}
  return g;
 };
 gond(-1.2,-3.2,1.8,0); gond(1.25,-2.9,1.6,0);

 // présentoir de foulards / hijabs au premier plan gauche
 const rack=new T.Group();rack.position.set(-2.05,0,-0.95);s.add(rack);
 B(.9,.04,.5,M('#d8c8ad'),0,.75,0,rack);B(.9,.04,.5,M('#d8c8ad'),0,1.35,0,rack);B(.9,.04,.5,M('#d8c8ad'),0,1.95,0,rack);
 for(const [x,z] of [[-.4,-.2],[.4,-.2],[-.4,.2],[.4,.2]])B(.04,2.05,.04,M('#b79a74'),x,1.02,z,rack);
 B(.5,.03,.04,M('#b79a74'),0,2.15,0,rack);
 const scarfTex=(type,bg,fg)=>tex(256,320,(g,w,h)=>{
  g.fillStyle=bg;g.fillRect(0,0,w,h);g.strokeStyle=fg;g.fillStyle=fg;g.lineWidth=3;g.globalAlpha=.95;
  if(type==='sakura'){for(let i=0;i<26;i++){const x=(i*53)%w,y=(i*71)%h;for(let p=0;p<5;p++){const a=p*Math.PI*2/5;g.beginPath();g.ellipse(x+Math.cos(a)*10,y+Math.sin(a)*10,8,5,a,0,7);g.fill()}g.beginPath();g.arc(x,y,3,0,7);g.fillStyle='#ffd2da';g.fill();g.fillStyle=fg;}}
  else if(type==='wave'){g.beginPath();for(let y=20;y<h;y+=28){for(let x=0;x<=w;x+=8){const yy=y+Math.sin(x/22)*8+(x%44<22?0:0);if(x===0)g.moveTo(x,yy);else g.lineTo(x,yy);} }g.stroke();for(let y=34;y<h;y+=28){g.beginPath();for(let x=0;x<=w;x+=8){const yy=y+Math.sin(x/22+1)*6; if(x===0)g.moveTo(x,yy);else g.lineTo(x,yy);}g.stroke();}}
  else if(type==='fan'){for(let y=30;y<h;y+=70)for(let x=25;x<w;x+=70){g.beginPath();g.moveTo(x,y);g.arc(x,y,28,Math.PI,0);g.closePath();g.stroke();g.beginPath();g.moveTo(x,y);g.arc(x,y,16,Math.PI,0);g.stroke();g.beginPath();g.moveTo(x-28,y);g.lineTo(x+28,y);g.stroke();}}
  else {for(let y=18;y<h;y+=36)for(let x=18;x<w;x+=36){g.strokeRect(x-10,y-10,20,20);g.beginPath();g.arc(x,y,5,0,7);g.stroke();}}
  g.globalAlpha=1;g.strokeStyle='rgba(255,255,255,.35)';g.strokeRect(8,8,w-16,h-16);
 });
 const scarfDefs=[['sakura','#f7d7df','#d85a7a'],['wave','#dceef8','#2f6fa8'],['fan','#fff1cc','#d98a2b'],['sakura','#efe6f8','#8b5fa8'],['wave','#e8f6ef','#3f8a6a'],['fan','#fde7d8','#d45b4a']];
 for(let i=0;i<6;i++){
  const [type,bg,fg]=scarfDefs[i];const x=-.3+(i%3)*.3;const y=i<3?1.55:0.95;const z=-.12+(i%2)*.08;
  const geo=new T.PlaneGeometry(.26,.62,6,10);const pos=geo.attributes.position;for(let k=0;k<pos.count;k++){const yy=pos.getY(k);pos.setZ(k,Math.sin(yy*6+i)*.025 + ( (yy+0.31)*0.08 )); pos.setX(k,pos.getX(k)+Math.sin(yy*3+i)*.015);} pos.needsUpdate=true; geo.computeVertexNormals();
  const m=new T.MeshStandardMaterial({map:scarfTex(type,bg,fg),side:T.DoubleSide,roughness:.8});
  const mesh=new T.Mesh(geo,m);mesh.position.set(x,y,z);mesh.rotation.y=(i%2?-.18:.18);mesh.rotation.x=.05;mesh.castShadow=true;mesh.userData.scarf=1;mesh.userData.base=mesh.rotation.y;rack.add(mesh);
 }
 // petit panneau au-dessus du présentoir
 pan(.95,.32,ec('着物柄スカーフ','#ffef7a','#d63a2f',512,160,62),-2.05,2.45,-0.95,0,true);
 pan(.55,.22,ec('人気','#ff4d6d','#fff',256,100,58),-1.52,2.05,-0.9,.15,true);

 // miroir sur pied (côté droit avant, mais hors zone interdite)
 const mirror=new T.Group();mirror.position.set(2.0,0,-0.95);mirror.rotation.y=-.35;s.add(mirror);
 B(.55,.04,.35,M('#caa77d'),0,.02,0,mirror);
 B(.04,1.75,.04,M('#b99266'),-.22,.9,0,mirror);B(.04,1.75,.04,M('#b99266'),.22,.9,0,mirror);
 B(.5,.06,.05,M('#b99266'),0,1.75,0,mirror);
 RB(.5,1.45,.04,.03,M('#f2efe8'),0,1.05,0,mirror);
 const mir=add(new T.PlaneGeometry(.42,1.28),new T.MeshStandardMaterial({color:'#d9eef6',metalness:.25,roughness:.08,emissive:'#9fc7d6',emissiveIntensity:.15}),0,1.05,.025,false,mirror);

 // comptoir de caisse sur le côté droit
 const counter=new T.Group();counter.position.set(2.2,0,-1.55);counter.rotation.y=-Math.PI/2;s.add(counter);
 RB(1.6,.9,.62,.03,M('#fff7ea'),0,.45,0,counter);B(1.66,.07,.7,M('#f0d44a'),0,.93,0,counter);
 B(1.55,.16,.02,M('#ff4d4d'),0,.72,.32,counter);B(1.55,.06,.02,M('#ffffff'),0,.58,.32,counter);
 pan(.6,.22,ec('レジ','#ff4d4d','#fff',300,110,74),0,.42,.32,0,true);
 // caisse enregistreuse
 RB(.34,.2,.28,.02,M('#f2f2f2'),-.35,1.08,.02,counter);RB(.28,.14,.03,.01,M('#2f3b45'),-.35,1.22,.12,counter);
 // petit porte-bonheur/chat tirelire stylisé (générique)
 add(new T.SphereGeometry(.09,18,14),M('#fff3cf'),.25,1.05,.05,false,counter);add(new T.SphereGeometry(.03,12,10),M('#ff8fb0'),.22,1.05,.13,false,counter);add(new T.SphereGeometry(.03,12,10),M('#ff8fb0'),.28,1.05,.13,false,counter);
 // panier de petits articles près caisse
 RB(.45,.22,.32,.03,M('#9ad7ff'),.55,1.04,-.05,counter);for(let i=0;i<7;i++)add(new T.SphereGeometry(.045,10,8),M(C[i% C.length]),.42+(i%3)*.1,1.1+.03*(i%2),-.12+Math.floor(i/3)*.1,false,counter);

 // panneaux de prix suspendus / écrits à la main (jaunes/rouges) qui bougent
 const signs=[];
 const makeSign=(txt,x,y,z,ry=0,w=.5,h=.28,bg='#ffe93a',fg='#d61f1f')=>{const p=pan(w,h,tex(256,140,g=>{g.fillStyle=bg;g.fillRect(0,0,256,140);g.strokeStyle=fg;g.lineWidth=6;g.strokeRect(10,10,236,120);g.fillStyle=fg;g.font='900 72px "Noto Sans CJK JP",sans-serif';g.textAlign='center';g.textBaseline='middle';g.save();g.translate(128,74);g.rotate(-.05);g.fillText(txt,0,0);g.restore();g.fillStyle='#fff';g.fillRect(18,18,54,24);g.fillStyle=fg;g.font='900 18px sans-serif';g.fillText('税込',45,30);}),x,y,z,ry,true);signs.push(p);return p;};
 makeSign('¥299',-1.2,2.55,-3.0,0,.55,.3);
 makeSign('¥199',.2,2.65,-2.6,0,.5,.28,'#fff06a','#e02a2a');
 makeSign('¥399',1.2,2.45,-2.4,0,.52,.28,'#ffef6e','#d92b2b');
 makeSign('¥599',-2.1,2.7,-4.6,0,.55,.3,'#ffe13a','#d10000');
 makeSign('¥99',2.1,2.6,-4.2,0,.45,.26,'#fff27a','#e03030');

 // guirlande / banderoles colorées au plafond (profondeur)
 for(let i=0;i<18;i++){const x=-2.6+i*.32;const y=3.55+Math.sin(i*.7)*.08;const z=-2.2-(i%3)*.4;const c=C[i%C.length];const f=add(new T.PlaneGeometry(.16,.24),new T.MeshBasicMaterial({color:new T.Color(c),side:T.DoubleSide}),x,y,z,false);f.rotation.y=i*.1;f.userData.flag=1;f.userData.base=y;f.userData.i=i;signs.push(f);}

 // petites corbeilles au sol remplies d'articles (couleurs)
 const basket=(x,z,c1)=>{
  RB(.62,.28,.42,.04,M(c1),x,.14,z);RB(.58,.18,.38,.02,M('#fff8ea'),x,.25,z);
  for(let i=0;i<10;i++){const c=C[(i*2)%C.length];const it=add(new T.SphereGeometry(.07,10,8),M(c),x-.2+(i%4)*.13,.3+Math.floor(i/4)*.08,z-.1+((i%2)*.18),false);it.userData.bob=1;it.userData.i=i;}
 };
 basket(-2.0,-2.1,'#ff7a7a'); basket(.0,-2.45,'#7fd3ff');

 // affiches mur droit (japonais)
 pan(.8,.9,tex(400,500,g=>{g.fillStyle='#ff4fa3';g.fillRect(0,0,400,500);g.fillStyle='#fff';g.font='900 90px "Noto Sans CJK JP",sans-serif';g.textAlign='center';g.fillText('新作',200,150);g.fillStyle='#ffeef7';g.font='900 56px "Noto Sans CJK JP",sans-serif';g.fillText('コスメ',200,250);g.fillStyle='#fff';g.font='900 72px "Noto Sans CJK JP",sans-serif';g.fillText('¥500',200,390);g.strokeStyle='#fff';g.lineWidth=10;g.strokeRect(20,20,360,460);}),3.13,1.9,-3.2,-Math.PI/2);
 pan(.65,.45,ec('まとめ買い',' #5ac8fa','#ffffff',360,200,72),3.13,2.7,-1.8,-Math.PI/2);

 // lampes/blobs lumineux et éclairage blanc néon
 spot('#ffffff',55,-1.8,3.7,1.5,0,.5,-1,.85,true);
 spot('#ffffff',55,1.8,3.7,1.5,0,.5,-1,.85,true);
 spot('#fffaf0',28,0,3.2,-2.5,0,1,-3,.9,false);
 spot('#ffeef6',10,-2.0,2.2,-0.8,-2,1,-1,.7,false);

 // petits objets suspendus qui bougent légèrement (animation)
 const hang=[];for(let i=0;i<6;i++){const x=-1.5+i*.65;const y=3.2;const z=-1.4-(i%2)*.7;const sgn=add(new T.CylinderGeometry(.005,.005,.45,6),M('#bbbbbb'),x,y-.2,z,false);const b=add(new T.SphereGeometry(.11,16,12),M(C[(i+2)%C.length]),x,y-.48,z,false);hang.push({sgn,b,base:x,i,z});}

 return {anime(t){
  signs.forEach((p,i)=>{ if(p.userData.swing){p.rotation.z=Math.sin(t*1.6+i*.7)*.08;p.position.y+=(Math.sin(t*1.6+i*.7)*.0008);} if(p.userData.flag){p.rotation.z=Math.sin(t*2+i*.5)*.18;p.position.y=p.userData.base+Math.sin(t*1.8+i*.4)*.02;} });
  hang.forEach((h,i)=>{const a=Math.sin(t*1.4+i*.8)*.08;h.b.position.x=h.base+Math.sin(a)*.22;h.b.position.y=3.2-.45*Math.cos(a);h.sgn.rotation.z=a;h.sgn.position.x=h.base+Math.sin(a)*.11;h.sgn.position.y=3.2-.22*Math.cos(a);});
  rack.children.forEach(ch=>{if(ch.userData&&ch.userData.scarf){ch.rotation.y=ch.userData.base+Math.sin(t*1.2+ch.position.y*2)*.04;}});
 }};
};
