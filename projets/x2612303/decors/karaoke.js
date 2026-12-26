export default ({T,s,r,M,add,B,RB,tex,spot})=>{
 s.background=new T.Color('#120a18');r.toneMappingExposure=1.35;
 s.add(new T.HemisphereLight('#a88cff','#1a1020',.65));
 const jp=z=>`900 ${z}px "Noto Sans CJK JP",sans-serif`;

 // sol et murs
 const sol=add(new T.PlaneGeometry(10,12),M('#2a1f2a',{roughness:.85,metalness:.05}),0,0,-1,false);sol.rotation.x=-Math.PI/2;
 // tapis discret
 const tapis=add(new T.PlaneGeometry(3.2,2.4),new T.MeshStandardMaterial({map:tex(256,256,g=>{g.fillStyle='#3a2038';g.fillRect(0,0,256,256);g.strokeStyle='#6b3a62';g.lineWidth=10;g.strokeRect(12,12,232,232);g.strokeStyle='rgba(255,120,200,.25)';g.lineWidth=3;g.strokeRect(34,34,188,188);for(let i=0;i<120;i++){g.fillStyle=`rgba(255,255,255,${(i%7)*.01})`;g.fillRect((i*37)%256,(i*53)%256,2,2)}}),roughness:.95}),0,.003,-1.8,false);tapis.rotation.x=-Math.PI/2;
 const mur=M('#3a2c3f',{roughness:.9});
 B(8,3.4,.12,mur,0,1.7,-4.2); // fond
 B(.12,3.4,10,mur,-3.2,1.7,-1); // gauche
 B(.12,3.4,10,mur,3.2,1.7,-1); // droite
 B(8,.12,10,M('#1b141d',{roughness:.95}),0,3.35,-1); // plafond
 // plinthes et panneaux muraux
 B(8,.18,.06,M('#1a1218'),0,.09,-4.14);
 for(const x of[-3.14,3.14]) B(.06,1.2,.08,M('#5a3a5a'),x,.7,-2.2);
 // panneaux acoustiques
 for(let i=0;i<5;i++) for(let j=0;j<2;j++){
  const p=add(new T.BoxGeometry(.55,.55,.06),M((i+j)%2?'#4a3048':'#35263a',{roughness:.95}),-2.2+i*1.1,2.35+j*.7,-4.13);
 }

 // grand écran mural avec paysage coloré + paroles fictives
 const ecranTex=tex(1024,576,(g,w,h)=>{
  // paysage coloré (ciel coucher de soleil sur ville)
  const sky=g.createLinearGradient(0,0,0,h*.7);sky.addColorStop(0,'#2b1b6a');sky.addColorStop(.35,'#ff4fa3');sky.addColorStop(.6,'#ffb36b');sky.addColorStop(1,'#3a1f5c');
  g.fillStyle=sky;g.fillRect(0,0,w,h*.72);
  // soleil
  const sun=g.createRadialGradient(w*.68,h*.42,10,w*.68,h*.42,120);sun.addColorStop(0,'#fff6c9');sun.addColorStop(.4,'#ffcc66');sun.addColorStop(1,'rgba(255,120,80,0)');
  g.fillStyle=sun;g.fillRect(w*.5, h*.1, w*.4, h*.6);
  // montagnes/collines
  g.fillStyle='#4b2a6a';g.beginPath();g.moveTo(0,h*.72);g.lineTo(0,h*.45);g.lineTo(120,h*.52);g.lineTo(260,h*.34);g.lineTo(420,h*.5);g.lineTo(620,h*.28);g.lineTo(820,h*.48);g.lineTo(w,h*.38);g.lineTo(w,h*.72);g.fill();
  // ville silhouette
  g.fillStyle='#1a1030';g.fillRect(0,h*.58,w,h*.2);
  for(let i=0;i<22;i++){const bw=28+ (i*17)%40,bh=40+(i*31)%120,bx=i*48-10;g.fillRect(bx,h*.58-bh,bw,bh+40);
   g.fillStyle='rgba(255,240,180,.7)';for(let y=h*.58-bh+8;y<h*.58-6;y+=18)for(let x=bx+5;x<bx+bw-6;x+=12)if((x+y+i)%3)g.fillRect(x,y,5,8);g.fillStyle='#1a1030';}
  // sol reflet
  const sea=g.createLinearGradient(0,h*.72,0,h);sea.addColorStop(0,'#5a2d7a');sea.addColorStop(1,'#140b24');g.fillStyle=sea;g.fillRect(0,h*.72,w,h*.28);
  g.fillStyle='rgba(255,180,120,.18)';for(let i=0;i<18;i++)g.fillRect(w*.55+i*6,h*.72+i*8,140-i*8,3);
  // barre paroles
  g.fillStyle='rgba(10,5,20,.55)';g.fillRect(0,h*.74,w,h*.26);
  // paroles fictives
  g.font=jp(44);g.textAlign='center';g.fillStyle='#ffffff';g.fillText('きらめく夜に  夢を歌おう',w/2,h*.84);
  g.font=jp(30);g.fillStyle='#7df0ff';g.fillText('Kirameku yoru ni  yume o utaou',w/2,h*.91);
  // ligne de progression
  g.fillStyle='rgba(255,255,255,.2)';g.fillRect(w*.15,h*.955,w*.7,8);
  g.fillStyle='#ff5fb8';g.fillRect(w*.15,h*.955,w*.32,8);
  g.fillStyle='#fff';g.beginPath();g.arc(w*.47,h*.959,10,0,7);g.fill();
  // petits notes
  g.fillStyle='rgba(255,255,255,.75)';g.font='700 34px sans-serif';g.fillText('♪',w*.12,h*.18);g.fillText('♫',w*.88,h*.24);
 });
 const ecranMat=new T.MeshBasicMaterial({map:ecranTex,toneMapped:false});
 const ecran=add(new T.PlaneGeometry(3.2,1.8),ecranMat,0,2.0,-4.12,false);
 // cadre écran
 const cadre=M('#141018',{roughness:.4,metalness:.3});
 for(const [w2,h2,x,y] of [[3.35,.08,0,2.95],[3.35,.08,0,1.05],[.08,1.98,-1.64,2.0],[.08,1.98,1.64,2.0]]) B(w2,h2,.1,cadre,x,y,-4.08);
 // haut-parleurs autour écran
 for(const sx of[-2.15,2.15]){
  RB(.45,.7,.28,.04,M('#1b1a22',{roughness:.5,metalness:.2}),sx,2.0,-3.95);
  add(new T.CylinderGeometry(.14,.14,.03,24),M('#2a2a33'),sx,2.15,-3.8).rotation.x=Math.PI/2;
  add(new T.CylinderGeometry(.08,.08,.035,24),M('#555b66'),sx,1.85,-3.8).rotation.x=Math.PI/2;
 }

 // banquette en cuir sombre en forme de U
 const cuir=M('#2a2430',{roughness:.35,metalness:.15});
 const coussin=M('#3a3342',{roughness:.45,metalness:.1});
 // dossier arrière
 RB(3.0,.95,.35,.08,cuir,0,.72,-3.25);
 RB(2.8,.35,.18,.06,coussin,0,.95,-3.08);
 // assise arrière
 RB(3.0,.28,1.0,.08,cuir,0,.28,-2.85);
 // côtés gauche/droite
 RB(.35,.85,1.8,.08,cuir,-1.45,.66,-2.15);
 RB(.35,.85,1.8,.08,cuir,1.45,.66,-2.15);
 RB(.28,.28,1.7,.07,cuir,-1.2,.28,-2.15);
 RB(.28,.28,1.7,.07,cuir,1.2,.28,-2.15);
 // accoudoirs
 RB(.35,.18,.9,.05,coussin,-1.45,.88,-2.25);
 RB(.35,.18,.9,.05,coussin,1.45,.88,-2.25);
 // base
 B(3.2,.12,2.2,M('#1a171d'),0,.06,-2.45);

 // table basse
 RB(1.1,.06,.7,.03,M('#1f1a22',{roughness:.3,metalness:.2}),0,.42,-1.55);
 // pieds table
 for(const [x,z] of [[-.45,-1.8],[.45,-1.8],[-.45,-1.3],[.45,-1.3]]) add(new T.CylinderGeometry(.025,.03,.4,10),M('#777',{metalness:.7,roughness:.25}),x,.2,z);
 // plateau verre reflet
 RB(1.02,.015,.62,.02,new T.MeshStandardMaterial({color:'#8a7a9a',transparent:true,opacity:.25,roughness:.1,metalness:.2}),0,.455,-1.55);

 // deux microphones sur la table
 const mic=(x,rot)=>{
  const g=new T.Group();g.position.set(x,.49,-1.55);g.rotation.y=rot;s.add(g);
  add(new T.CylinderGeometry(.03,.035,.05,16),M('#2b2b2b',{metalness:.6,roughness:.3}),0,.025,0,true,g);
  add(new T.CylinderGeometry(.012,.012,.18,12),M('#8a8f96',{metalness:.8,roughness:.2}),0,.14,0,true,g);
  const head=add(new T.SphereGeometry(.045,18,14),M('#555a60',{metalness:.7,roughness:.25}),0,.25,0,true,g);
  // grille
  add(new T.SphereGeometry(.048,12,10),new T.MeshStandardMaterial({color:'#3a3f45',wireframe:true,metalness:.5,roughness:.4}),0,.25,0,false,g);
  // mousse anti-pop petite bague
  add(new T.TorusGeometry(.03,.006,8,20),M('#222'),0,.09,0,false,g).rotation.x=Math.PI/2;
  return g;
 };
 mic(-.22,.25); mic(.22,-.2);

 // télécommande de sélection sur la table
 const remote=RB(.12,.025,.28,.02,M('#1f1f26',{roughness:.4,metalness:.2}),-.42,.47,-1.42);
 remote.rotation.y=.15;
 const remoteScreen=add(new T.PlaneGeometry(.08,.1),new T.MeshBasicMaterial({map:tex(128,160,g=>{g.fillStyle='#7fd6ff';g.fillRect(0,0,128,160);g.fillStyle='#113';g.font='700 22px sans-serif';g.fillText('曲検索',28,40);g.fillStyle='#1a4a7a';g.fillRect(16,60,96,20);g.fillRect(16,90,96,20);g.fillRect(16,120,96,20);g.fillStyle='#fff';g.font='16px sans-serif';g.fillText('Tokyo Song',22,75);g.fillText('Blue Night',24,105);g.fillText('Sakura Pop',22,135);}),toneMapped:false}),-.42,.486,-1.42,false);
 remoteScreen.rotation.x=-Math.PI/2;remoteScreen.rotation.z=.15;

 // menu plastifié de boissons et snacks
 const menu=add(new T.BoxGeometry(.22,.3,.01),M('#f6f2e8',{roughness:.6}),.48,.61,-1.48);
 menu.rotation.x=-.55; menu.rotation.z=-.2;
 add(new T.PlaneGeometry(.19,.26),new T.MeshBasicMaterial({map:tex(256,360,g=>{g.fillStyle='#fffaf0';g.fillRect(0,0,256,360);g.fillStyle='#ff4fa3';g.fillRect(0,0,256,52);g.fillStyle='#fff';g.font=jp(28);g.textAlign='center';g.fillText('DRINK MENU',128,36);g.fillStyle='#333';g.font='700 20px sans-serif';g.textAlign='left';['🍹 Soda  ¥300','🍵 Tea   ¥250','🍺 Beer  ¥500','🍟 Fries ¥400','🍰 Cake  ¥450','🍙 Onigiri ¥200'].forEach((t,i)=>g.fillText(t,20,95+i*40));g.strokeStyle='#ff9ad0';g.lineWidth=4;g.strokeRect(8,8,240,344);}),toneMapped:false}),.48,.615,-1.474).rotation.set(-.55,0,-.2);

 // verres / snacks sur table
 add(new T.CylinderGeometry(.045,.04,.11,20),new T.MeshStandardMaterial({color:'#cfefff',transparent:true,opacity:.45,roughness:.05,metalness:.1}),.05,.52,-1.42);
 add(new T.CylinderGeometry(.035,.035,.01,20),M('#d8d0c8'),.05,.465,-1.42);
 // paille
 B(.004,.14,.004,M('#ff6fb1'),.07,.55,-1.41).rotation.z=.2;
 // bol snacks
 add(new T.SphereGeometry(.09,20,14,0,Math.PI*2,0,Math.PI/2),M('#1f4f6a',{roughness:.4}),-.05,.49,-1.68).rotation.x=Math.PI;
 for(let i=0;i<9;i++){const p=add(new T.SphereGeometry(.022,8,6),M(['#f2c94c','#e8a44a','#f6d36a'][i%3]),-.07+i*.015,.5,-1.7+(i%2)*.02);p.scale.y=.5;}

 // tambourin posé sur banquette côté
 const tamb=add(new T.TorusGeometry(.11,.025,10,28),M('#d44b6a',{roughness:.5}),.95,.56,-2.35);
 tamb.rotation.x=Math.PI/2.3; tamb.rotation.y=.4;
 add(new T.CylinderGeometry(.1,.1,.02,24),new T.MeshStandardMaterial({color:'#f5ead8',transparent:true,opacity:.7,roughness:.6}),.95,.56,-2.35).rotation.x=Math.PI/2.3;

 // livre de chansons
 const song=RB(.2,.03,.28,.01,M('#2f6fb0',{roughness:.7}),-0.95,.44,-2.6);
 song.rotation.y=-.3;
 add(new T.PlaneGeometry(.17,.24),new T.MeshBasicMaterial({map:tex(128,180,g=>{g.fillStyle='#3a86c8';g.fillRect(0,0,128,180);g.fillStyle='#fff';g.font=jp(26);g.textAlign='center';g.fillText('SONG',64,50);g.fillText('BOOK',64,84);g.font='18px sans-serif';g.fillText('♪ ♫ ♪',64,130);}),toneMapped:false}),-0.95,.458,-2.6).rotation.set(-Math.PI/2,0,-.3);

 // lumières d'ambiance clignotantes (rose et bleu)
 const amb=[];
 const mk=(c,x,y,z,I=18,d=6)=>{const l=new T.PointLight(c,I,d,1.6);l.position.set(x,y,z);s.add(l);const b=add(new T.SphereGeometry(.05,12,10),new T.MeshBasicMaterial({color:c}),x,y,z);amb.push({l,b,c});return l};
 mk('#ff4fb0',-2.2,2.9,-2.5,14,7);
 mk('#4fd8ff',2.2,2.9,-2.5,14,7);
 mk('#ff4fb0',-1.2,2.6,-3.6,10,5);
 mk('#4fd8ff',1.2,2.6,-3.6,10,5);
 // bande LED plafond
 const led1=B(3.8,.03,.03,new T.MeshBasicMaterial({color:'#ff4fb0'}),0,3.18,-3.4);
 const led2=B(3.8,.03,.03,new T.MeshBasicMaterial({color:'#4fd8ff'}),0,3.1,-3.2);
 // petites LED murales
 for(let i=0;i<8;i++){const c=i%2?'#4fd8ff':'#ff4fb0';const p=add(new T.SphereGeometry(.025,8,8),new T.MeshBasicMaterial({color:c}),-2.8+i*.8,1.15,-4.1);amb.push({l:null,b:p,c,small:true});}

 // spot principal doux
 spot('#fff0f8',22,0,3.1,1.5,0,.9,-1.5,.9,true);
 spot('#ff9ad0',10,-1.8,2.8,0,-.5,1.2,-2.5,.7,false);
 spot('#8adfff',10,1.8,2.8,0,.5,1.2,-2.5,.7,false);

 // machine karaoké / boîtier sous écran
 RB(.9,.22,.25,.03,M('#1a1a20',{roughness:.4,metalness:.3}),0,.62,-3.6);
 add(new T.PlaneGeometry(.35,.08),new T.MeshBasicMaterial({color:'#35e0a0',toneMapped:false}),-.15,.64,-3.47);
 for(let i=0;i<4;i++) add(new T.CylinderGeometry(.015,.015,.02,10),M('#666',{metalness:.7}),.2+i*.08,.64,-3.47).rotation.x=Math.PI/2;

 return {anime(t){
  // clignotement lumières rose/bleu
  amb.forEach((a,i)=>{
   const on = (Math.sin(t*3.2+i*1.7)+Math.sin(t*5.1+i*.9))>0.1;
   const pulse = .45+.55*(.5+.5*Math.sin(t*4.5+i*1.3));
   if(a.l){a.l.intensity=(on?1:.25)*(i<2?14:10)*pulse;}
   a.b.material.color.set(a.c).multiplyScalar(on?1.6:.35);
  });
  led1.material.color.set('#ff4fb0').multiplyScalar(.5+.5*Math.max(0,Math.sin(t*4.0)));
  led2.material.color.set('#4fd8ff').multiplyScalar(.5+.5*Math.max(0,Math.sin(t*4.0+1.6)));
  // écran: faire défiler légèrement la barre/progression par redraw léger via offset? on anime via scale pulsation globale
  ecran.material.color.setScalar(.92+.08*Math.sin(t*2.2));
 }};
};
