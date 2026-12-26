export default ({T,s,r,M,add,B,RB,tex,spot})=>{
 s.background=new T.Color('#f6ead8');r.toneMappingExposure=1.35;s.add(new T.HemisphereLight('#fff4dc','#d8c5a2',1.45));
 const jp=z=>`900 ${z}px "Noto Sans CJK JP",sans-serif`,bois=(a,b,w=512,h=512,n=10)=>tex(w,h,g=>{g.fillStyle=a;g.fillRect(0,0,w,h);for(let i=0;i<n;i++){g.fillStyle=b;g.fillRect(i*w/n,0,2,h)}for(let i=0;i<260;i++){g.fillStyle='rgba(90,60,30,.05)';g.fillRect((i*73)%w,(i*131)%h,2,40+i%80)}});
 const S=(t,o={})=>new T.MeshStandardMaterial({map:t,roughness:.72,...o});
 // sol et murs bois clair
 const f=add(new T.PlaneGeometry(12,14),S(bois('#ead7b7','#dfc89f',1024,1024,14)),0,0,-1,false);f.rotation.x=-Math.PI/2;
 const mur=S(bois('#f2e4cc','#e8d7b8',1024,512,20),{roughness:.82});add(new T.BoxGeometry(12,3.6,.1),mur,0,1.8,-4);add(new T.BoxGeometry(.1,3.6,10),mur,-3.2,1.8,-1);add(new T.BoxGeometry(.1,3.6,10),mur,3.3,1.8,-1);
 B(12,.12,10,M('#d8c29a'),0,3.55,-1);for(let k=-3;k<4;k++)B(.12,.16,10,M('#cdb488'),k*1.0,3.42,-1);
 // grande fenêtre / lumière douce au fond
 const fen=add(new T.PlaneGeometry(3.8,1.4),new T.MeshBasicMaterial({map:tex(512,256,(g,w,h)=>{const gr=g.createLinearGradient(0,0,0,h);gr.addColorStop(0,'#fff6d8');gr.addColorStop(1,'#f2dca8');g.fillStyle=gr;g.fillRect(0,0,w,h);g.strokeStyle='rgba(255,255,255,.5)';g.lineWidth=10;g.strokeRect(20,20,w-40,h-40);g.strokeStyle='rgba(210,180,120,.8)';g.lineWidth=8;g.beginPath();g.moveTo(w/2,0);g.lineTo(w/2,h);g.moveTo(0,h/2);g.lineTo(w,h/2);g.stroke()})}), -1.2,2.15,-3.94);
 fen.receiveShadow=false;
 const glow=new T.PointLight('#ffe7a8',2.2,8,1.8);glow.position.set(-1.2,2.2,-3.2);s.add(glow);

 // menus illustrant du poulet
 const menu=(x,titre,prix,top)=>{const m=add(new T.BoxGeometry(.78,1.15,.04),S(tex(256,420,(g,w,h)=>{g.fillStyle='#fff9ef';g.fillRect(0,0,w,h);g.strokeStyle='#7a5a35';g.lineWidth=10;g.strokeRect(10,10,w-20,h-20);g.fillStyle='#2e7d5b';g.fillRect(0,0,w,74);g.fillStyle='#fff';g.font=jp(40);g.textAlign='center';g.fillText(titre,w/2,52);g.fillStyle='#f8e7bf';g.beginPath();g.ellipse(w/2,170,86,56,0,0,Math.PI*2);g.fill();g.strokeStyle='#d3b07a';g.lineWidth=4;g.stroke();
   // bol de ramen poulet stylisé
   g.fillStyle='#d84a3a';g.beginPath();g.moveTo(w/2-86,220);g.quadraticCurveTo(w/2,292,w/2+86,220);g.closePath();g.fill();g.fillStyle='#f5df9a';g.beginPath();g.ellipse(w/2,215,76,26,0,0,Math.PI*2);g.fill();g.strokeStyle='#f0c96a';g.lineWidth=5;for(let i=0;i<6;i++){g.beginPath();g.arc(w/2-45+i*18,214,10,Math.PI,.1);g.stroke()}g.fillStyle='#f2c98b';g.beginPath();g.ellipse(w/2-28,206,22,12,-.2,0,Math.PI*2);g.fill();g.beginPath();g.ellipse(w/2+30,204,22,12,.2,0,Math.PI*2);g.fill();g.fillStyle='#7dbb5a';for(let i=0;i<7;i++){g.beginPath();g.arc(w/2-24+i*8,228,4,0,Math.PI*2);g.fill()}
   g.fillStyle='#5a3a1f';g.font='700 34px "Noto Sans CJK JP",sans-serif';g.fillText('チキン',w/2,330);g.font='700 28px Nunito,sans-serif';g.fillStyle='#2e7d5b';g.fillText(prix,w/2,378);})),x,top,-3.92);m.rotation.z=x<0?.02:-.02;return m};
 menu(-2.2,'ハラール','¥980',2.45);menu(-1.35,'チキン','¥1080',2.45);
 // petit panneau "No Pork / No Alcohol"
 const sign=add(new T.PlaneGeometry(.9,.45),new T.MeshBasicMaterial({map:tex(512,256,(g,w,h)=>{g.fillStyle='#2e7d5b';g.fillRect(0,0,w,h);g.strokeStyle='#f3e6bf';g.lineWidth=14;g.strokeRect(12,12,w-24,h-24);g.fillStyle='#fff';g.font='900 56px Nunito,sans-serif';g.textAlign='center';g.fillText('NO PORK',w/2,108);g.fillText('NO ALCOHOL',w/2,182);}),transparent:true}),2.45,2.45,-3.9);
 sign.rotation.z=.03;

 // comptoir bois clair
 RB(5.6,.96,.62,.03,S(bois('#d3a56a','#c28f55',1024,256,24),{roughness:.55}),.1,.48,-1.52);
 RB(5.7,.08,.8,.03,S(bois('#f0d4a8','#e6c58f',1024,128,3),{roughness:.32}),.1,1.0,-1.5);
 // façade avant du comptoir avec motif
 const front=add(new T.BoxGeometry(5.5,.72,.04),S(tex(1024,256,(g,w,h)=>{g.fillStyle='#e8cfaa';g.fillRect(0,0,w,h);g.strokeStyle='#c9a777';g.lineWidth=10;for(let x=30;x<w;x+=120){g.strokeRect(x,22,70,h-44)}g.fillStyle='#d9bf95';for(let i=0;i<300;i++)g.fillRect((i*67)%w,(i*37)%h,3,3)}),{roughness:.8}),.1,.42,-1.2);front.receiveShadow=true;

 // tabourets
 for(const x of[-1.9,-.95,.55,1.7]){add(new T.CylinderGeometry(.19,.19,.07,24),M('#2f7d5b'),x,.62,-.72);add(new T.CylinderGeometry(.03,.03,.6,10),M('#7a6a58'),x,.3,-.72);add(new T.CylinderGeometry(.17,.19,.03,24),M('#6a5a48'),x,.02,-.72)}
 // bols de ramen poulet
 const bol=(x,z)=>{const g=new T.Group();g.position.set(x,1.04,z);s.add(g);add(new T.CylinderGeometry(.19,.1,.13,32),M('#2f7d5b',{roughness:.35}),0,.07,0,true,g);add(new T.TorusGeometry(.195,.015,10,30),M('#e8d7b0'),0,.13,0,false,g).rotation.x=Math.PI/2;add(new T.CylinderGeometry(.175,.175,.01,32),M('#ead7a0',{roughness:.25}),0,.135,0,false,g);
  for(let k=0;k<8;k++){const n=add(new T.TorusGeometry(.05+.01*(k%3),.008,6,20),M('#f4dc98'),.05*Math.cos(k*2),.142,.05*Math.sin(k*2),false,g);n.rotation.x=Math.PI/2}
  // toppings poulet + oeuf
  add(new T.SphereGeometry(.045,14,10),M('#fff6e6'),.08,.14,.05,true,g);add(new T.SphereGeometry(.02,10,8),M('#f2b44a'),.08,.15,.05,false,g);
  for(const [px,pz,ry] of [[-.07,.03,.2],[ -.01,-.03,-.3],[.03,.08,.6]]){const ch=add(new T.BoxGeometry(.08,.02,.05),M('#f0cfa0'),px,.146,pz,false,g);ch.rotation.y=ry}
  for(let k=0;k<6;k++)add(new T.SphereGeometry(.012,6,6),M('#6ca85a'),-.03+.02*k,.15,.07,false,g);
  add(new T.CylinderGeometry(.008,.008,.22,8),M('#d8c49a'),-.12,.23,.02,false,g).rotation.z=.5;add(new T.CylinderGeometry(.008,.008,.22,8),M('#d8c49a'),-.09,.23,.03,false,g).rotation.z=.35;
 };
 bol(-.95,-1.45);bol(1.7,-1.42);
 // thé / condiments
 for(const x of[-1.5,.25,2.2]){add(new T.CylinderGeometry(.05,.05,.17,16),M('#4f7b57'),x,1.12,-1.62);add(new T.CylinderGeometry(.055,.055,.01,16),M('#7aa07e'),x,1.205,-1.62)}
 add(new T.CylinderGeometry(.07,.06,.14,16),M('#f0e7d7'),-.35,1.1,-1.58);add(new T.CylinderGeometry(.015,.015,.08,8),M('#8a7660'),-.35,1.2,-1.58);

 // cuisine arrière propre
 B(4.8,.9,.7,S(bois('#e2c89f','#d5b889',512,128,12),{roughness:.55}),.4,.45,-3.3);
 for(const x of[-1.2,-.1,1.0,2.1]){add(new T.CylinderGeometry(.3,.3,.42,28),M('#d7dde2',{metalness:.7,roughness:.25}),x,1.12,-3.3);add(new T.TorusGeometry(.3,.018,10,28),M('#eef2f5',{metalness:.7,roughness:.2}),x,1.34,-3.3).rotation.x=Math.PI/2;add(new T.CylinderGeometry(.28,.28,.015,24),M('#d8c07a',{metalness:.2,roughness:.35}),x,1.33,-3.3)}
 // étagères avec bols
 for(let e=0;e<2;e++){const y=2.0+e*.45;B(4.6,.06,.28,S(bois('#deb97f','#d2a96e',512,64,8)),.3,y,-3.75);for(let k=0;k<9;k++){add(new T.CylinderGeometry(.11,.08,.1,18),M(k%2?'#2f7d5b':'#f2eee6',{roughness:.35}),-1.8+k*.45,y+.08,-3.75);if(k%3===0)add(new T.SphereGeometry(.05,10,8),M('#f4e3b2'),-1.8+k*.45,y+.18,-3.75)}}

 // noren avec croissant de lune
 const noren=[];for(let k=0;k<5;k++){const t=tex(256,260,(g,w,h)=>{g.fillStyle='#2f7d5b';g.fillRect(0,0,w,h);g.fillStyle='#f3ead7';g.fillRect(0,0,w,28);g.fillStyle='#f6f0df';g.font='900 54px "Noto Sans CJK JP",sans-serif';g.textAlign='center';g.fillText('ハラール'[k]||'',w/2,122);
  // croissant de lune
  g.fillStyle='#f4e2a4';g.beginPath();g.arc(w/2,188,34,0,Math.PI*2);g.fill();g.globalCompositeOperation='destination-out';g.beginPath();g.arc(w/2+14,180,30,0,Math.PI*2);g.fill();g.globalCompositeOperation='source-over';
  g.strokeStyle='rgba(255,255,255,.18)';g.lineWidth=4;g.strokeRect(10,40,w-20,h-55);});const n=add(new T.PlaneGeometry(.8,.62),new T.MeshStandardMaterial({map:t,side:T.DoubleSide,roughness:.9}),-1.6+k*.82,3.0,-1.9);noren.push(n)}
 B(4.4,.08,.1,M('#cda775'),0,3.33,-1.9);

 // lanterne verte Halal
 const lan=[];const ltex=tex(512,256,(g,w,h)=>{g.fillStyle='#2f8f63';g.fillRect(0,0,w,h);g.strokeStyle='rgba(20,60,40,.25)';g.lineWidth=5;for(let y=16;y<h;y+=28){g.beginPath();g.moveTo(0,y);g.lineTo(w,y);g.stroke()}g.fillStyle='#fff8dc';g.font='900 82px "Noto Sans CJK JP",sans-serif';g.textAlign='center';g.fillText('ハラール',w/2,118);g.font='700 34px Nunito,sans-serif';g.fillText('HALAL',w/2,170);g.strokeStyle='#f4e2a4';g.lineWidth=10;g.strokeRect(14,14,w-28,h-28)});
 for(const [x,y,z,sc] of [[-0.2,2.72,-1.25,1],[-2.1,2.85,-2.8,.7],[2.2,2.85,-2.8,.7]]){const l=add(new T.SphereGeometry(.25*sc,28,20),new T.MeshStandardMaterial({map:ltex,emissive:'#7dffbe',emissiveIntensity:.45,emissiveMap:ltex}),x,y,z);l.scale.y=1.25;lan.push(l);const p=new T.PointLight('#9fffd0',x===-0.2?4.5:1.6,5,1.6);p.position.set(x,y-.2,z+.15);s.add(p)}
 // petite lanterne chaude d'ambiance
 const warm=new T.PointLight('#ffdca8',2.2,6,1.8);warm.position.set(1.6,2.3,-1.2);s.add(warm);

 // plantes et détails
 const plante=(x,z)=>{const g0=new T.Group();g0.position.set(x,0,z);s.add(g0);add(new T.CylinderGeometry(.13,.16,.28,16),M('#d8c4a0'),0,.14,0,true,g0);add(new T.CylinderGeometry(.11,.11,.03,16),M('#5a4633'),0,.28,0,false,g0);for(let i=0;i<8;i++){const leaf=add(new T.SphereGeometry(.16,10,8),M(i%2?'#5ea86f':'#3f8d5a'),.08*Math.cos(i),.52+.06*(i%3),.08*Math.sin(i),false,g0);leaf.scale.set(1,.35,1);leaf.rotation.z=.7*Math.cos(i);leaf.rotation.x=.7*Math.sin(i)}}
 plante(-2.7,-1.0);plante(2.9,-1.0);
 // cadre chat porte-bonheur discret
 const cat=add(new T.PlaneGeometry(.35,.42),new T.MeshBasicMaterial({map:tex(128,160,(g,w,h)=>{g.fillStyle='#fff8ee';g.fillRect(0,0,w,h);g.strokeStyle='#caa06a';g.lineWidth=8;g.strokeRect(6,6,w-12,h-12);g.fillStyle='#f2f2f2';g.beginPath();g.arc(w/2,96,34,0,Math.PI*2);g.fill();g.beginPath();g.moveTo(34,72);g.lineTo(48,36);g.lineTo(62,68);g.closePath();g.fill();g.beginPath();g.moveTo(94,72);g.lineTo(80,36);g.lineTo(66,68);g.closePath();g.fill();g.fillStyle='#2b2b2b';g.beginPath();g.arc(52,92,4,0,Math.PI*2);g.fill();g.beginPath();g.arc(76,92,4,0,Math.PI*2);g.fill();g.fillStyle='#e89a9a';g.beginPath();g.arc(w/2,104,4,0,Math.PI*2);g.fill();g.strokeStyle='#caa06a';g.lineWidth=5;g.strokeRect(28,120,72,18);g.fillStyle='#2f7d5b';g.font='700 16px sans-serif';g.textAlign='center';g.fillText('HALAL',w/2,134);})}),2.8,1.8,-3.88);

 spot('#fff2d0',42,1.0,3.2,2.2,.2,.9,-1,.85,true);spot('#bff7d8',18,-1.2,3.0,-1.4,-.8,1,-2.8,.9,false);spot('#ffd89d',26,2.2,3.1,-1.2,1.5,.9,-2.2,.85,false);
 // vapeur douce
 const va=[];const vt=tex(128,128,g=>{const q=g.createRadialGradient(64,64,4,64,64,62);q.addColorStop(0,'rgba(255,255,255,.45)');q.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=q;g.fillRect(0,0,128,128)});
 for(const x of[-.95,1.7])for(let k=0;k<4;k++){const v=new T.Sprite(new T.SpriteMaterial({map:vt,transparent:true,depthWrite:false,opacity:.5}));s.add(v);va.push([v,x,k/4])}

 return {anime(t){for(const[v,x,k]of va){const u=(t*.25+k)%1;v.position.set(x+.05*Math.sin(t+k*7),1.2+u*.7,-1.42);v.scale.setScalar(.22+u*.35);v.material.opacity=.35*Math.sin(Math.PI*u)}lan.forEach((l,i)=>{l.rotation.z=.03*Math.sin(t*1.1+i*2);l.position.y+=(Math.sin(t*2+i)*.0005)});noren.forEach((n,i)=>n.rotation.x=.04*Math.sin(t*1.3+i*.9))}};
};
