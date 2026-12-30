export default ({T,s,r,M,add,B,RB,tex,spot})=>{
 // Stand de soba du 31 décembre au soir : comptoir ouvert sur la rue, noren 年越しそば, calendrier « 31 », horloge 23 h,
 // kadomatsu (bambous du Nouvel An) et shimekazari, marmites fumantes, lanternes.
 s.background=new T.Color('#0f1522');s.fog=new T.Fog('#0f1522',9,24);r.toneMappingExposure=1.15;
 s.add(new T.HemisphereLight('#8fa6d8','#20160f',.75));
 const jp=z=>`900 ${z}px "Noto Sans CJK JP",sans-serif`;
 const S=(t,o={})=>new T.MeshStandardMaterial({map:t,roughness:.75,...o});
 const bois=(a,b,w=1024,h=512,n=18)=>tex(w,h,g=>{g.fillStyle=a;g.fillRect(0,0,w,h);for(let i=0;i<n;i++){g.fillStyle=b;g.fillRect(i*w/n,0,4,h)}for(let i=0;i<220;i++){g.fillStyle='rgba(30,14,6,.06)';g.fillRect((i*73)%w,(i*131)%h,2,40+i%120)}});
 // rue
 const sol=add(new T.PlaneGeometry(16,12),S(tex(512,512,g=>{g.fillStyle='#3b3a3f';g.fillRect(0,0,512,512);g.strokeStyle='rgba(15,15,20,.45)';g.lineWidth=3;for(let y=0;y<512;y+=40){for(let x=(y/40%2)*30;x<512;x+=60){g.strokeRect(x,y,60,40)}}for(let i=0;i<60;i++){g.fillStyle='rgba(255,170,90,.06)';g.fillRect((i*97)%512,(i*53)%512,40,6)}}),{roughness:.35,metalness:.15}),0,0,1,false);sol.rotation.x=-Math.PI/2;
 // mur du fond de la boutique (intérieur éclairé) + façade
 B(9,4.2,.3,S(bois('#4a2e1c','#36210f',1024,512,22),{roughness:.85}),0,2.1,-3.0);
 add(new T.PlaneGeometry(6.2,2.1),new T.MeshStandardMaterial({color:'#f3d9a8',emissive:'#f0b868',emissiveIntensity:.35,roughness:.9}),0,1.95,-2.84,false);
 // auvent
 const auvent=B(7.4,.16,1.4,M('#22262e',{roughness:.6}),0,3.15,-1.9);auvent.rotation.x=.2;
 // grande enseigne : そば
 add(new T.PlaneGeometry(2.4,.66),S(tex(480,132,g=>{g.fillStyle='#e9dcc0';g.fillRect(0,0,480,132);g.strokeStyle='#3a2418';g.lineWidth=10;g.strokeRect(5,5,470,122);g.fillStyle='#1d1a18';g.font=jp(90);g.textAlign='center';g.fillText('そば処',240,102)}),{roughness:.9}),0,3.85,-2.82,false);
 // noren blanc à 4 pans : 年 越 し そ ば (texte en colonne sur un seul tissu pour la lisibilité)
 const noren=[];['年越し','そば'].forEach((c,i)=>{const t=tex(240,200,g=>{g.fillStyle='#f4efe4';g.fillRect(0,0,240,200);g.fillStyle='#1f2a3a';g.font=jp(c.length>2?66:84);g.textAlign='center';g.fillText(c,120,128);g.fillStyle='rgba(0,0,0,.12)';g.fillRect(0,0,240,12)});const n=add(new T.PlaneGeometry(.95,.8),S(t,{side:T.DoubleSide,roughness:.95}),-.5+i*1.0,3.0,-2.6,false);n.userData.i=i;noren.push(n)});
 B(2.3,.05,.05,M('#5a3a24'),0,3.42,-2.6);
 // comptoir en bois clair devant
 B(5.6,.86,.62,S(bois('#b88a5a','#9c7246',1024,256,30),{roughness:.7}),0,.43,-1.5);
 B(5.8,.08,.75,M('#d7b083',{roughness:.5}),0,.9,-1.5);
 // bols sur le comptoir + marmites fumantes derrière
 const bol=(x,z)=>{const g=new T.Group();g.position.set(x,.94,z);s.add(g);add(new T.CylinderGeometry(.16,.1,.12,20),M('#b3262a',{roughness:.4}),0,.06,0,false,g);add(new T.CylinderGeometry(.15,.15,.01,20),M('#7a4a26'),0,.115,0,false,g);return g};
 [-2.3,-1.7,1.9,2.4].forEach((x,i)=>bol(x,-1.45+(i%2)*.1));
 const vap=[];
 const puff=tex(128,128,g=>{const gr=g.createRadialGradient(64,64,4,64,64,62);gr.addColorStop(0,'rgba(255,255,255,.55)');gr.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=gr;g.fillRect(0,0,128,128)});
 for(const x of [-1.3,1.25]){add(new T.CylinderGeometry(.34,.3,.42,22),M('#8a8f96',{metalness:.6,roughness:.35}),x,1.3,-2.35);for(let k=0;k<5;k++){const sp=new T.Sprite(new T.SpriteMaterial({map:puff,transparent:true,depthWrite:false}));sp.position.set(x,1.6,-2.35);sp.scale.set(.6,.6,.6);s.add(sp);vap.push({sp,x,k})}}
 // calendrier mural : 31 DEC 大晦日 (bien visible derrière le comptoir, à gauche)
 add(new T.PlaneGeometry(.6,.78),S(tex(240,310,(g,w,h)=>{g.fillStyle='#fbf7ef';g.fillRect(0,0,w,h);g.fillStyle='#c8372d';g.fillRect(0,0,w,70);g.fillStyle='#fff';g.font='700 44px Fredoka, sans-serif';g.textAlign='center';g.fillText('DEC',w/2,52);g.fillStyle='#c8372d';g.font='900 150px Fredoka, sans-serif';g.fillText('31',w/2,210);g.fillStyle='#1d1a18';g.font=jp(40);g.fillText('大晦日',w/2,280)}),{roughness:.9,emissive:'#ffffff',emissiveIntensity:.08}),-1.0,2.22,-2.8,false);
 // horloge murale : 23:00 (à droite)
 const hor=new T.Group();hor.position.set(1.05,2.25,-2.8);hor.scale.setScalar(.8);s.add(hor);
 add(new T.CircleGeometry(.36,40),M('#fbf7ef',{roughness:.6}),0,0,0,false,hor);add(new T.RingGeometry(.36,.41,40),M('#3a2418'),0,0,.001,false,hor);
 for(let k=0;k<12;k++){const a=k/12*Math.PI*2;B(.025,k%3?.04:.07,.01,M('#1d1a18'),Math.sin(a)*.3,Math.cos(a)*.3,.01,hor)}
 const ah=B(.03,.2,.01,M('#1d1a18'),0,0,.02,hor);ah.geometry.translate(0,.1,0);ah.position.set(0,0,.02);ah.rotation.z=Math.PI/6;   // aiguille des heures sur 11
 const am=B(.022,.3,.01,M('#1d1a18'),0,0,.025,hor);am.geometry.translate(0,.15,0);am.position.set(0,0,.025);
 // shimekazari (corde de paille) au-dessus du noren
 const corde=add(new T.TorusGeometry(.5,.06,10,30,Math.PI),M('#d8b36a',{roughness:.9}),0,3.62,-2.58,false);corde.rotation.z=Math.PI;
 add(new T.PlaneGeometry(.22,.36),M('#f4efe4',{side:T.DoubleSide}),-.18,3.34,-2.57,false);add(new T.PlaneGeometry(.22,.36),M('#f4efe4',{side:T.DoubleSide}),.18,3.34,-2.57,false);
 add(new T.SphereGeometry(.1,14,10),M('#ff8a2a',{roughness:.5}),0,3.49,-2.54,false);
 // kadomatsu de chaque côté du stand
 const kado=x=>{const g=new T.Group();g.position.set(x,0,-.95);s.add(g);add(new T.CylinderGeometry(.34,.38,.55,18),M('#c9a46a',{roughness:.9}),0,.27,0,false,g);
  [[0,1.5],[-.12,1.2],[.12,1.05]].forEach(([dx,h])=>{const b=add(new T.CylinderGeometry(.07,.07,h,12),M('#6fa04a',{roughness:.6}),dx,.55+h/2,0,false,g);const c=add(new T.CircleGeometry(.07,12),M('#d9e8b8'),dx,.55+h+.005,0,false,g);c.rotation.x=-Math.PI/2.6});
  for(let k=0;k<7;k++){const p=add(new T.ConeGeometry(.16,.4,7),M('#2f6a3a',{roughness:.8}),Math.cos(k)*.24,.7,Math.sin(k)*.24,false,g);p.rotation.z=Math.cos(k)*.6}
  add(new T.TorusGeometry(.36,.035,8,24),M('#c8372d'),0,.4,0,false,g).rotation.x=Math.PI/2;return g};
 kado(-1.75);kado(1.8);
 // lanternes rouges そば
 const lt=tex(256,256,g=>{g.fillStyle='#d8382a';g.fillRect(0,0,256,256);for(let y=20;y<256;y+=26){g.fillStyle='rgba(60,10,5,.25)';g.fillRect(0,y,256,3)}g.fillStyle='#1a0e0a';g.font=jp(96);g.textAlign='center';g.fillText('そば',128,165)});
 const lan=[];
 for(const x of [-2.6,2.6]){const c=new T.Group();c.position.set(x,2.55,-1.4);s.add(c);const l=add(new T.SphereGeometry(.34,24,18),new T.MeshStandardMaterial({map:lt,emissive:'#ff5a2a',emissiveMap:lt,emissiveIntensity:.8,roughness:.7}),0,0,0,false,c);l.scale.y=1.3;const p=new T.PointLight('#ff8a4a',5,6,1.5);c.add(p);lan.push({c,p,ph:x})}
 spot('#ffcf90',34,0,3.4,1.5,0,1.0,-1.6,.8,true);
 const lune=new T.DirectionalLight('#9fb4e6',.5);lune.position.set(-4,6,4);s.add(lune);
 return {anime(t){
  lan.forEach(o=>{o.c.rotation.z=Math.sin(t*1.2+o.ph)*.05;o.p.intensity=4.6+Math.sin(t*2.1+o.ph)*.5});
  noren.forEach((n,i)=>{n.rotation.x=Math.sin(t*1.4+i*.8)*.05});
  vap.forEach(o=>{const u=((t*.45+o.k/5)%1);o.sp.position.set(o.x+Math.sin(u*6+o.k)*.08,1.55+u*1.1,-2.35);o.sp.material.opacity=(1-u)*.85;o.sp.scale.setScalar(.35+u*.7)});
  am.rotation.z=-(t*.02)%(Math.PI*2);
 }};
};
