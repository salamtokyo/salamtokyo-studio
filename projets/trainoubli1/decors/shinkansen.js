export default ({T,s,r,M,add,B,RB,tex,spot})=>{
 s.background=new T.Color('#dce8f2');
 r.toneMappingExposure=1.18;
 s.add(new T.HemisphereLight('#f6fbff','#9aa3ad',1.45));

 const jp=z=>`900 ${z}px "Noto Sans CJK JP",sans-serif`;

 // sol moquette grise
 const moq=tex(256,256,g=>{g.fillStyle='#8b9096';g.fillRect(0,0,256,256);
  for(let i=0;i<1200;i++){g.fillStyle=`rgba(${120+Math.random()*40},${124+Math.random()*40},${130+Math.random()*40},.35)`;g.fillRect(Math.random()*256,Math.random()*256,2,2)}
  for(let y=0;y<256;y+=32){g.strokeStyle='rgba(60,60,65,.12)';g.lineWidth=1;g.beginPath();g.moveTo(0,y);g.lineTo(256,y);g.stroke()}
 });
 moq.wrapS=moq.wrapT=T.RepeatWrapping; moq.repeat.set(6,10);
 const sol=add(new T.PlaneGeometry(6,12),new T.MeshStandardMaterial({map:moq,roughness:.95}),0,.001,-2,false);
 sol.rotation.x=-Math.PI/2;
 // tapis couloir central
 const tapis=add(new T.PlaneGeometry(.9,10),new T.MeshStandardMaterial({color:'#7f868d',roughness:.96}),0,.003,-1,false);
 tapis.rotation.x=-Math.PI/2;

 // murs et plafond cabine
 const mur=M('#eef2f5',{roughness:.55});
 B(6,3.4,.12,mur,0,1.7,-4.2); // fond
 B(.12,3.4,12,mur,-2.2,1.7,-1); // gauche
 B(.12,3.4,12,mur,2.2,1.7,-1);  // droite
 B(6,.12,12,M('#f7f9fb',{roughness:.4}),0,3.35,-1); // plafond
 // plinthes
 B(6,.35,.08,M('#cfd6dc'),0,.18,-4.14);
 B(.08,.35,12,M('#cfd6dc'),-2.14,.18,-1);
 B(.08,.35,12,M('#cfd6dc'),2.14,.18,-1);
 // bande bleue decorative
 B(6,.08,.03,M('#4a8cc7'),0,2.55,-4.13);
 B(.03,.08,12,M('#4a8cc7'),-2.13,2.55,-1);
 B(.03,.08,12,M('#4a8cc7'),2.13,2.55,-1);

 // fenêtres avec paysage qui défile
 const makePaysage=()=>tex(1024,256,(g,w,h)=>{
  const q=g.createLinearGradient(0,0,0,h);q.addColorStop(0,'#8fd0ff');q.addColorStop(.55,'#cfeeff');q.addColorStop(1,'#d9e7d2');
  g.fillStyle=q;g.fillRect(0,0,w,h);
  g.fillStyle='#7fa6c2';g.beginPath();g.moveTo(0,h*.6);for(let x=0;x<=w;x+=40){g.lineTo(x,h*(.38+.08*Math.sin(x*.02)+(x%120?.03:-.04)))}g.lineTo(w,h);g.lineTo(0,h);g.fill();
  g.fillStyle='#93b88f';g.beginPath();g.moveTo(0,h*.72);for(let x=0;x<=w;x+=30){g.lineTo(x,h*(.68+.04*Math.sin(x*.05+1)))}g.lineTo(w,h);g.lineTo(0,h);g.fill();
  for(let x=0;x<w;x+=70){const hh=18+((x*37)%22);g.fillStyle=['#d8dbe2','#c9ced8','#e2ddd6'][(x/70|0)%3];g.fillRect(x+10,h*.7-hh,28,hh);
   g.fillStyle='#6b8f63';g.beginPath();g.arc(x+52,h*.68,14,0,7);g.fill();}
  g.fillStyle='rgba(255,255,255,.7)';for(let x=30;x<w;x+=160){g.beginPath();g.ellipse(x,50,38,14,0,0,7);g.ellipse(x+28,56,26,11,0,0,7);g.fill();}
  for(let x=60;x<w;x+=180){g.fillStyle='#8a8f96';g.fillRect(x,h*.35,4,h*.45);g.fillRect(x-18,h*.38,40,3);}
 });
 const paysage1=makePaysage(), paysage2=makePaysage();
 [paysage1,paysage2].forEach(t=>{t.wrapS=t.wrapT=T.RepeatWrapping;t.repeat.set(1,1)});
 const fenMat1=new T.MeshBasicMaterial({map:paysage1,toneMapped:false});
 const fenMat2=new T.MeshBasicMaterial({map:paysage2,toneMapped:false});
 const cadre=M('#d7dde2',{roughness:.35,metalness:.2});

 for(const side of[-1,1]){
  for(let row=0;row<3;row++){
   const z=-0.2-row*1.45;
   const vit=add(new T.PlaneGeometry(1.35,.95),side<0?fenMat1:fenMat2,side*2.14,1.72,z,false);
   vit.rotation.y=side<0?Math.PI/2:-Math.PI/2;
   // cadre
   B(.06,1.05,.06,cadre,side*2.13,1.72,z-.68);
   B(.06,1.05,.06,cadre,side*2.13,1.72,z+.68);
   B(.06,.06,1.42,cadre,side*2.13,2.24,z);
   B(.06,.06,1.42,cadre,side*2.13,1.2,z);
   // store
   add(new T.BoxGeometry(.06,.08,1.25),M('#e8edf1'),side*2.11,2.22,z);
   // tablette rebord sous fenêtre
   add(new T.BoxGeometry(.1,.04,1.3),M('#e2e8ee',{roughness:.35}),side*2.08,1.16,z);
  }
 }

 // rangées de sièges bleus
 const siegeBleu=M('#3f6fb6',{roughness:.72});
 const siegeFonce=M('#2f5ea3',{roughness:.75});
 const appui=M('#dfe6ec',{roughness:.45,metalness:.15});
 const acc=M('#7f8a94',{roughness:.4,metalness:.35});

 function siege(x,z,rot=0,avecTablette=true){
  const ass=add(new T.BoxGeometry(.52,.12,.52),siegeBleu,x,.46,z); ass.rotation.y=rot;
  const dos=add(new T.BoxGeometry(.52,.62,.1),siegeBleu,x+Math.sin(rot)*(-.22),.82,z+Math.cos(rot)*(-.22)); dos.rotation.y=rot;
  const ap=add(new T.BoxGeometry(.28,.18,.07),M('#eef3f7'),x+Math.sin(rot)*(-.24),1.08,z+Math.cos(rot)*(-.24)); ap.rotation.y=rot;
  for(const sx of[-.3,.3]){
   const ax=x+Math.cos(rot)*sx+Math.sin(rot)*(-.05);
   const az=z-Math.sin(rot)*sx+Math.cos(rot)*(-.05);
   const ar=add(new T.BoxGeometry(.06,.1,.42),appui,ax,.56,az); ar.rotation.y=rot;
   const mont=add(new T.BoxGeometry(.04,.18,.06),acc,ax,.47,az+Math.cos(rot)*(-.1)); mont.rotation.y=rot;
  }
  const pied=add(new T.BoxGeometry(.38,.28,.08),M('#7a828b'),x+Math.sin(rot)*.05,.18,z+Math.cos(rot)*.05); pied.rotation.y=rot;
  if(avecTablette){
   const tab=add(new T.BoxGeometry(.34,.025,.22),M('#d8dde3',{roughness:.35,metalness:.1}),x+Math.sin(rot)*(-.32),.72,z+Math.cos(rot)*(-.32)); tab.rotation.y=rot; tab.rotation.x=.18;
  }
  const poc=add(new T.BoxGeometry(.34,.18,.01),siegeFonce,x+Math.sin(rot)*(-.28),.62,z+Math.cos(rot)*(-.28)); poc.rotation.y=rot;
 }

 // rangées (z négatif = plus loin de caméra). Les personnages sont assis aux rangées -0.15 et -1.35.
 // Pas de tablette sur la rangée la plus proche (éviter devant les persos)
 for(const z of[-0.15]){ siege(-1.05,z,0,false); siege(-0.55,z,0,false); siege(0.55,z,0,false); siege(1.05,z,0,false); }
 for(const z of[-1.35,-2.55]){ siege(-1.05,z,0,true); siege(-0.55,z,0,true); siege(0.55,z,0,true); siege(1.05,z,0,true); }

 // tablettes rabattables côté dossier pour la rangée du milieu (visibles)
 for(const x of[-0.62,0.62]){ add(new T.BoxGeometry(.3,.02,.18),M('#d9dee3',{roughness:.3,metalness:.2}),x,.78,-0.75); }

 // porte au fond + zone couloir
 B(1.25,2.45,.08,M('#dbe2e8'),0,1.22,-4.05);
 B(1.35,2.55,.05,M('#b9c5cf'),0,1.25,-4.09);
 add(new T.PlaneGeometry(.55,.8),new T.MeshBasicMaterial({color:'#a9d3ef'}),0,1.65,-4.0,false);
 B(.62,.06,.06,M('#b9c5cf'),0,2.08,-4.0);
 B(.62,.06,.06,M('#b9c5cf'),0,1.22,-4.0);
 B(.06,.92,.06,M('#b9c5cf'),-.28,1.65,-4.0);
 B(.06,.92,.06,M('#b9c5cf'),.28,1.65,-4.0);
 add(new T.CylinderGeometry(.015,.015,.18,10),M('#9aa6b1',{metalness:.6,roughness:.25}),.45,1.1,-3.98).rotation.z=Math.PI/2;

 // écran LED au-dessus de la porte
 const ledTex=tex(1024,160,(g,w,h)=>{
  g.fillStyle='#111418';g.fillRect(0,0,w,h);
  g.strokeStyle='#2a3138';g.lineWidth=6;g.strokeRect(3,3,w-6,h-6);
  g.fillStyle='#ffb34d';g.font=jp(54);g.textBaseline='middle';
  g.fillText('  次は  Hiroshima   広島   Next: Hiroshima   Thank you for riding.   ', 20, h/2+2);
  g.fillStyle='rgba(255,180,60,.08)';for(let x=0;x<w;x+=6)for(let y=0;y<h;y+=6)g.fillRect(x,y,2,2);
 });
 ledTex.wrapS=T.RepeatWrapping; ledTex.repeat.set(1,1);
 add(new T.BoxGeometry(2.1,.34,.08),M('#1a1f24',{roughness:.4,metalness:.3}),0,2.58,-4.0);
 add(new T.PlaneGeometry(1.96,.22),new T.MeshBasicMaterial({map:ledTex,toneMapped:false}),0,2.58,-3.955,false);
 add(new T.BoxGeometry(.45,.04,.02),new T.MeshBasicMaterial({color:'#66d98a'}),-.75,2.34,-3.95,false);

 // porte-bagages supérieur
 for(const side of[-1,1]){
  add(new T.BoxGeometry(.55,.04,5.2),M('#d8e0e8',{roughness:.35,metalness:.2}),side*1.72,2.45,-1.2);
  add(new T.BoxGeometry(.03,.18,5.2),M('#c9d3dc',{metalness:.25,roughness:.3}),side*1.46,2.5,-1.2);
  add(new T.BoxGeometry(.03,.18,5.2),M('#c9d3dc',{metalness:.25,roughness:.3}),side*1.98,2.5,-1.2);
  for(let z=-3.2;z<=1.2;z+=1.2){
   const bar=add(new T.CylinderGeometry(.012,.012,.9,8),M('#b7c4cf',{metalness:.6,roughness:.2}),side*1.2,2.55,z);
   bar.rotation.x=Math.PI/2;
  }
  RB(.32,.2,.22,.03,M('#5a6e7f'),side*1.72,2.58,-2.2);
  RB(.26,.18,.18,.03,M('#8a5a44'),side*1.68,2.56,-0.8);
  RB(.28,.16,.2,.03,M('#4f6b57'),side*1.72,2.56,-3.2);
 }

 // plafonniers linéaires
 const lumieres=[];
 for(let z=-3.2;z<=1.2;z+=1.1){
  const panneau=add(new T.BoxGeometry(.9,.03,.32),new T.MeshStandardMaterial({color:'#f8fbff',emissive:'#fff6d8',emissiveIntensity:.9,roughness:.2}),0,3.28,z);
  add(new T.BoxGeometry(.75,.015,.08),new T.MeshBasicMaterial({color:'#fffbe8'}),0,3.26,z,false);
  lumieres.push(panneau);
 }
 spot('#fff4d8',18,0,3.1,0.2,0,0,-1,.9,false);
 spot('#f2fbff',10,-1.2,2.8,-1.5,-1.2,.5,-2,.7,false);
 spot('#f2fbff',10,1.2,2.8,-1.5,1.2,.5,-2,.7,false);

 // panneaux info muraux
 for(let z=-3.2;z<=1.0;z+=1.45){
  const p=add(new T.PlaneGeometry(.5,.35),new T.MeshBasicMaterial({map:tex(256,180,(g,w,h)=>{g.fillStyle='#f7f9fb';g.fillRect(0,0,w,h);g.fillStyle='#2e6da8';g.fillRect(0,0,w,38);g.fillStyle='#fff';g.font=jp(24);g.fillText('Please keep quiet',16,26);g.fillStyle='#556';g.font=jp(18);g.fillText('静かにお願いします',16,78);g.fillText('Silence please',16,120);g.strokeStyle='#cfd8e0';g.lineWidth=4;g.strokeRect(2,2,w-4,h-4);})}),-2.13,1.15,z,false);
  p.rotation.y=Math.PI/2;
 }

 // poteau central
 add(new T.CylinderGeometry(.03,.03,2.8,10),M('#c5ced6',{metalness:.4,roughness:.3}),0,1.4,-2.8);

 // affiche Hiroshima au fond côté
 add(new T.PlaneGeometry(.7,.95),new T.MeshBasicMaterial({map:tex(350,480,(g,w,h)=>{
  const q=g.createLinearGradient(0,0,0,h);q.addColorStop(0,'#f7d7a8');q.addColorStop(1,'#f2efe8');g.fillStyle=q;g.fillRect(0,0,w,h);
  g.fillStyle='#d85a4a';g.beginPath();g.arc(w*.7,h*.38,70,0,7);g.fill();
  g.fillStyle='#2f6a4f';g.fillRect(0,h*.62,w,h*.38);
  g.fillStyle='#fff';g.font=jp(42);g.fillText('広島',28,86);
  g.fillStyle='#333';g.font=jp(24);g.fillText('HIROSHIMA',28,130);
  g.fillStyle='#6a4a3a';g.font=jp(18);g.fillText('お好み焼き • 平和記念公園',22,h-34);
 })}),1.45,1.45,-4.13,false);

 // petits détails: numéros de siège
 for(const [x,z,label] of [[-1.05,-0.15,'1A'],[-0.55,-0.15,'1B'],[0.55,-0.15,'1C'],[1.05,-0.15,'1D'],[-1.05,-1.35,'2A'],[-0.55,-1.35,'2B'],[0.55,-1.35,'2C'],[1.05,-1.35,'2D']]){
  const t=add(new T.PlaneGeometry(.12,.06),new T.MeshBasicMaterial({map:tex(96,48,(g,w,h)=>{g.fillStyle='#eef3f7';g.fillRect(0,0,w,h);g.fillStyle='#445';g.font='bold 28px sans-serif';g.textAlign='center';g.textBaseline='middle';g.fillText(label,w/2,h/2+2);})}),x,1.12,z-.28,false);
 }

 return {anime(t){
  paysage1.offset.x = (t*0.03)%1;
  paysage2.offset.x = (t*0.03+0.2)%1;
  ledTex.offset.x = (t*0.08)%2.2;
  lumieres.forEach((p,i)=>{p.material.emissiveIntensity=.85+.08*Math.sin(t*2+i);});
 }};
};
