export default ({T,s,r,M,add,B,RB,tex,spot})=>{
 s.background=new T.Color('#dfe8f2');r.toneMappingExposure=1.1;s.add(new T.HemisphereLight('#f6fbff','#b7c2b0',1.45));
 const jp=z=>`700 ${z}px "Noto Sans CJK JP",sans-serif`;
 const lum=(t,o={})=>new T.MeshBasicMaterial({map:t,...o});
 // sol et murs
 const sol=add(new T.PlaneGeometry(12,14),new T.MeshStandardMaterial({map:tex(512,512,(g,w,h)=>{g.fillStyle='#d8d2c8';g.fillRect(0,0,w,h);for(let y=0;y<h;y+=128){for(let x=0;x<w;x+=256){g.fillStyle=((x/256+y/128)%2)?'#d2ccc2':'#ddd7ce';g.fillRect(x+(y%256?128:0),y,256,128)} }g.strokeStyle='rgba(120,110,100,.18)';g.lineWidth=3;for(let y=0;y<=h;y+=128)for(let x=0;x<=w;x+=256){g.strokeRect(x+(y%256?128:0)+2,y+2,252,124)}}),roughness:.55,metalness:.05}),0,0,-2,false);sol.rotation.x=-Math.PI/2;
 const mur=M('#f3f1ec');B(10,3.4,.12,mur,0,1.7,-4.6);B(.12,3.4,12,mur,-3.2,1.7,0);B(.12,3.4,12,mur,3.2,1.7,0);B(10,.12,12,M('#f7f6f2'),0,3.35,0);
 B(10,.16,.04,M('#d9d4cb'),0,.08,-4.53); // plinthe
 // fenêtre sur gratte-ciels
 const ville=tex(1024,640,(g,w,h)=>{
  const ciel=g.createLinearGradient(0,0,0,h);ciel.addColorStop(0,'#9fd3f2');ciel.addColorStop(.6,'#d8eef9');ciel.addColorStop(1,'#eef7fb');g.fillStyle=ciel;g.fillRect(0,0,w,h);
  g.fillStyle='rgba(255,255,255,.7)';for(let i=0;i<8;i++){g.beginPath();g.ellipse(120+i*120,90+(i%3)*25,70,24,0,0,7);g.fill()}
  const cols=['#aab7c8','#93a3b8','#b7c3d1','#8798ad','#9eacbf'];
  for(let i=0;i<18;i++){const bw=40+i%5*18,bh=180+(i*53)%260,x=i*58-10;g.fillStyle=cols[i%cols.length];g.fillRect(x,h-bh,bw,bh);
   g.fillStyle='rgba(210,235,255,.35)';for(let y=h-bh+10;y<h-10;y+=22)for(let k=0;k<Math.floor(bw/14);k++){if((i+k*2+y)%5)g.fillRect(x+5+k*13,y,8,12)}
   if(i%4===0){g.fillStyle='#cfd8e3';g.fillRect(x+bw*.2,h-bh-18,bw*.6,18)}
  }
  // tour lointaine
  g.fillStyle='#b8c7d8';g.fillRect(760,h-420,90,420);g.fillRect(790,h-470,30,50);g.fillStyle='rgba(235,248,255,.5)';for(let y=h-400;y<h-30;y+=26)g.fillRect(772,y,66,12);
  g.fillStyle='#7fb0d6';g.fillRect(0,h-70,w,70);
 });
 const fen=add(new T.PlaneGeometry(3.2,1.9),new T.MeshBasicMaterial({map:ville}),-0.1,1.9,-4.53,false);
 const cadre=M('#c7ced6',{metalness:.2,roughness:.4});
 for(const[w,h,x,y]of[[3.36,.08,-.1,2.88],[3.36,.08,-.1,.92],[.08,2.04,-1.74,1.9],[.08,2.04,1.54,1.9],[.06,1.96,-.1,1.9],[3.24,.05,-.1,1.9]])B(w,h,.1,cadre,x,y,-4.5);
 B(3.3,.06,.5,M('#d8dde3'),-.1,.92,-4.25); // rebord
 // store
 B(3.3,.04,.42,M('#eef2f5'),-.1,2.84,-4.25);
 // plante près fenêtre
 const pot=M('#e8e3da');add(new T.CylinderGeometry(.22,.17,.34,20),pot,-1.25,.17,-3.8);
 add(new T.CylinderGeometry(.18,.18,.05,20),M('#5a4638'),-1.25,.34,-3.8);
 for(let i=0;i<14;i++){const a=i/14*Math.PI*2,r=.08+(i%3)*.03;const f=add(new T.SphereGeometry(.28,10,8),M(i%2?'#4f8e58':'#6aaa67'),-1.25+Math.cos(a)*r,.72+i%4*.12,-3.8+Math.sin(a)*r);f.scale.set(.42,1.1,.18);f.rotation.set(.7+Math.sin(i)*.4,a,-.8+Math.cos(i)*.3)}
 // distributeur de boissons
 const vend=M('#dfe5ea',{metalness:.25,roughness:.35});
 RB(.95,1.95,.72,.04,vend,2.2,.98,-3.95);
 add(new T.PlaneGeometry(.74,1.05),lum(tex(256,360,(g,w,h)=>{g.fillStyle='#0f2a44';g.fillRect(0,0,w,h);
  const cols=['#4fc3f7','#ff8a65','#aed581','#fff176','#ce93d8','#90caf9'];for(let r0=0;r0<4;r0++)for(let c=0;c<3;c++){const x=18+c*76,y=20+r0*78;g.fillStyle='rgba(255,255,255,.08)';g.fillRect(x-6,y-6,62,70);g.fillStyle=cols[(r0+c)%cols.length];g.fillRect(x,y,50,46);g.fillStyle='#fff';g.font='bold 16px sans-serif';g.textAlign='center';g.fillText(['お茶','水','炭酸','コーヒー','果汁','スポーツ'][ (r0*3+c)%6],x+25,y+62)}
  g.fillStyle='rgba(255,255,255,.08)';g.fillRect(0,320,w,40);g.fillStyle='#d7eefc';g.font='bold 22px sans-serif';g.fillText('のみもの',128,346);
 })),2.2,1.28,-3.58,false);
 RB(.82,.22,.62,.03,M('#c9d2da'),2.2,.22,-3.62); // bac
 B(.18,.12,.04,M('#1f2933'),2.55,.62,-3.58); // monnayeur
 add(new T.PlaneGeometry(.12,.18),new T.MeshBasicMaterial({color:'#9ff3ff'}),2.55,.82,-3.575,false);
 B(.95,.08,.74,M('#bfc9d2'),2.2,1.99,-3.95);
 // machine à café sur petite console
 RB(1.1,.9,.42,.03,M('#eceae6'),-2.35,.45,-3.9);
 RB(1.15,.06,.48,.02,M('#d8d3cb'),-2.35,.93,-3.9);
 RB(.34,.42,.3,.04,M('#2f3438'),-2.55,1.17,-3.9);
 RB(.2,.18,.2,.03,M('#3d4348'),-2.25,1.05,-3.86);
 add(new T.CylinderGeometry(.06,.06,.02,16),M('#1a1a1a'),-2.25,1.15,-3.86);
 add(new T.PlaneGeometry(.16,.08),new T.MeshBasicMaterial({color:'#7fe7ff'}),-2.55,1.28,-3.745,false);
 // tasses
 for(let i=0;i<3;i++){add(new T.CylinderGeometry(.04,.035,.06,12),M(['#fff','#f4efe8','#e8eef5'][i]),-2.02+i*.11,1.0,-3.86)}
 // table ronde et chaises
 RB(1.0,.06,.9,.45,M('#f2eee8',{roughness:.35}),-0.3,.74,-1.75); // plateau rond via boîte arrondie large
 const plateau=add(new T.CylinderGeometry(.62,.62,.05,36),M('#f5f1ea',{roughness:.35,metalness:.05}),-0.3,.74,-1.75);
 add(new T.CylinderGeometry(.06,.08,.72,16),M('#b8bcc2',{metalness:.4,roughness:.25}),-0.3,.36,-1.75);
 add(new T.CylinderGeometry(.28,.32,.04,20),M('#b8bcc2',{metalness:.4,roughness:.25}),-0.3,.02,-1.75);
 const chaise=(x,z,ry)=>{
  const gg=new T.Group();gg.position.set(x,0,z);gg.rotation.y=ry;s.add(gg);
  add(new T.CylinderGeometry(.22,.22,.04,20),M('#7da7c7'),0,.46,0,true,gg);
  RB(.42,.05,.44,.08,M('#7da7c7'),0,.46,0,gg);
  RB(.42,.46,.05,.08,M('#8eb5d2'),0,.72,-.18,gg);
  for(const[px,pz]of[[-.16,-.16],[.16,-.16],[-.16,.16],[.16,.16]]){const p=add(new T.CylinderGeometry(.02,.015,.45,10),M('#b8bcc2',{metalness:.4,roughness:.25}),px,.225,pz,true,gg);p.rotation.x=pz>0?.12:-.12;p.rotation.z=px>0?-.12:.12}
  return gg;
 };
 const chaises=[chaise(-0.95,.44,-1.7,0.35),chaise(0.35,.44,-1.7,-0.25),chaise(-1.05,.42,-2.35,1.2)];
 // magazines sur table
 B(.22,.015,.28,M('#7ec8a0'),-.55,.78,-1.65).rotation.y=.3;
 B(.2,.015,.26,M('#f2b7c6'),-.5,.795,-1.72).rotation.y=-.2;
 // poubelles de tri
 const bin=(x,c,label)=>{
  RB(.28,.52,.24,.03,M('#e8eaec',{metalness:.15,roughness:.45}),x,.26,-4.15);
  RB(.3,.05,.26,.02,M(c),x,.54,-4.15);
  add(new T.PlaneGeometry(.16,.12),lum(tex(128,96,(g,w,h)=>{g.fillStyle=c;g.fillRect(0,0,w,h);g.fillStyle='#fff';g.font=jp(34);g.textAlign='center';g.fillText(label,w/2,60)})),x,.34,-4.02,false);
 };
 bin(0.95,'#4a90d9','缶');bin(1.28,'#e67c73','PET');bin(1.61,'#7cb36b','燃');
 // calendrier mural
 const cal=add(new T.PlaneGeometry(.55,.72),new T.MeshStandardMaterial({map:tex(256,340,(g,w,h)=>{g.fillStyle='#fff';g.fillRect(0,0,w,h);g.fillStyle='#d9534f';g.fillRect(0,0,w,60);g.fillStyle='#fff';g.font=jp(28);g.textAlign='center';g.fillText('2026年 5月',w/2,40);g.fillStyle='#333';g.font='700 18px sans-serif';const days='日 月 火 水 木 金 土'.split(' ');for(let i=0;i<7;i++){g.fillStyle=i===0?'#d9534f':i===6?'#4a90d9':'#444';g.fillText(days[i],28+i*32,88)}g.font='500 17px sans-serif';let d=1;for(let row=0;row<5;row++)for(let col=0;col<7;col++){if(row===0&&col<5)continue;if(d>31)break;g.fillStyle=col===0?'#d9534f':col===6?'#4a90d9':'#333';if(d===15){g.fillStyle='#fff';g.beginPath();g.arc(28+col*32,108+row*38-6,14,0,7);g.fill();g.fillStyle='#d9534f'}g.fillText(String(d),28+col*32,108+row*38);d++}}),roughness:.8}),-2.2,1.95,-4.53,false);
 B(.58,.75,.02,M('#d0d5db'),-2.2,1.95,-4.545);
 // horloge
 const hor=add(new T.CircleGeometry(.22,40),new T.MeshStandardMaterial({map:tex(256,256,g=>{g.fillStyle='#fff';g.beginPath();g.arc(128,128,120,0,7);g.fill();g.strokeStyle='#e0e0e0';g.lineWidth=6;g.stroke();g.fillStyle='#333';for(let i=0;i<12;i++){const a=i/12*Math.PI*2;const r=i%3===0?8:4;g.beginPath();g.arc(128+Math.sin(a)*95,128-Math.cos(a)*95,r,0,7);g.fill()}g.strokeStyle='#333';g.lineWidth=8;g.lineCap='round';g.beginPath();g.moveTo(128,128);g.lineTo(128,72);g.stroke();g.lineWidth=5;g.beginPath();g.moveTo(128,128);g.lineTo(170,110);g.stroke();g.fillStyle='#d9534f';g.beginPath();g.arc(128,128,6,0,7);g.fill()})}),1.45,2.45,-4.53,false);
 add(new T.TorusGeometry(.235,.015,16,48),M('#d7dce2',{metalness:.4,roughness:.3}),1.45,2.45,-4.52).rotation.x=0;
 // affiche rappel
 const aff=add(new T.PlaneGeometry(.5,.65),lum(tex(256,340,(g,w,h)=>{g.fillStyle='#f8fbff';g.fillRect(0,0,w,h);g.strokeStyle='#7da7c7';g.lineWidth=10;g.strokeRect(10,10,w-20,h-20);g.fillStyle='#2b5f8a';g.font=jp(28);g.textAlign='center';g.fillText('休憩室',w/2,70);g.fillText('マナー',w/2,110);g.fillStyle='#444';g.font=jp(18);g.fillText('・私語は控えめに',w/2,170);g.fillText('・整理整頓',w/2,210);g.fillText('・分別を忘れずに',w/2,250);g.fillStyle='#7da7c7';g.fillRect(40,290,176,8)})), -2.85,1.8,-4.53,false);
 // clim / ventilation
 RB(1.0,.28,.35,.04,M('#f4f5f6'),0,3.0,-4.2);
 for(let i=0;i<6;i++)B(.7,.01,.18,M('#d7dbdf'),0,2.9-i*.025,-4.02);
 // lumière plafonnier
 const plaf=add(new T.CylinderGeometry(.34,.42,.08,28),M('#e7eaee',{metalness:.2,roughness:.35}),-.1,3.28,-1.8);
 const amp=add(new T.CylinderGeometry(.28,.28,.04,24),new T.MeshStandardMaterial({color:'#fff7df',emissive:'#ffe9a8',emissiveIntensity:.8}),-.1,3.23,-1.8);
 spot('#fff6df',28,-.1,3.1,-1.5,-.1,.7,-1.9,.75,true);
 spot('#dff1ff',8,1.4,2.8,-2.5,-.3,0,-3.5,.6,false);
 // petite table d'appoint près du distributeur
 RB(.6,.75,.35,.03,M('#f0ece6'),2.2,.38,-2.9);
 // panneau sortie (générique)
 add(new T.PlaneGeometry(.28,.14),lum(tex(128,64,(g,w,h)=>{g.fillStyle='#2f8f5b';g.fillRect(0,0,w,h);g.fillStyle='#fff';g.font='bold 26px sans-serif';g.textAlign='center';g.fillText('EXIT',w/2,42)})),2.9,2.8,-3.2,false).rotation.y=-Math.PI/2;
 // ombre douce au sol sous table
 const om=add(new T.CircleGeometry(.75,30),new T.MeshBasicMaterial({color:'#000',transparent:true,opacity:.08}),-.3,.01,-1.75,false);om.rotation.x=-Math.PI/2;

 const fum=[];for(let i=0;i<3;i++){const p=add(new T.SphereGeometry(.03,.02,.03,10),new T.MeshBasicMaterial({color:'#ffffff',transparent:true,opacity:0}),-2.25,1.22,-3.78,false);fum.push(p)}
 const led=add(new T.PlaneGeometry(.12,.18),new T.MeshBasicMaterial({color:'#9ff3ff',transparent:true,opacity:.9}),2.55,.82,-3.574,false);
 return {anime(t){
  // vapeur café
  fum.forEach((p,i)=>{const u=(t*.35+i/3)%1;p.position.y=1.2+u*.22;p.position.x=-2.25+Math.sin(t*2+i)*.015;p.material.opacity=(1-u)*.25});
  // lueur distributeur
  led.material.opacity=.55+.35*(Math.sin(t*2.4)*.5+.5);
  amp.material.emissiveIntensity=.7+.08*Math.sin(t*1.7);
  // léger balancement plante
  // (pas d'accès direct aux feuilles individuelles facilement, mais on garde l'animation subtile via lumière)
 }};
};
