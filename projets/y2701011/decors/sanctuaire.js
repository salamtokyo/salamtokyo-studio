export default ({T,s,r,M,add,B,RB,tex,spot})=>{
 // Allée d'un sanctuaire le matin du 1er janvier : torii vermillon, lanternes de pierre, shimenawa, banderoles 謹賀新年,
 // file d'attente (hatsumōde) au fond, et devant : le stand d'amazake avec deux marmites étiquetées 酒粕 et 米麹.
 s.background=new T.Color('#cfe3f4');s.fog=new T.Fog('#e6eef5',14,40);r.toneMappingExposure=1.05;
 s.add(new T.HemisphereLight('#ffffff','#b9a990',1.35));
 const sun=new T.DirectionalLight('#fff3dc',1.6);sun.position.set(-4,8,6);sun.castShadow=true;s.add(sun);
 const jp=z=>`900 ${z}px "Noto Sans CJK JP",sans-serif`;
 // ciel d'hiver dégagé
 add(new T.PlaneGeometry(90,40),new T.MeshBasicMaterial({map:tex(512,256,g=>{const gr=g.createLinearGradient(0,0,0,256);gr.addColorStop(0,'#8fc0ea');gr.addColorStop(1,'#e8f1f8');g.fillStyle=gr;g.fillRect(0,0,512,256)}),fog:false}),0,12,-34,false);
 // sol de gravier clair + allée de dalles
 const sol=add(new T.PlaneGeometry(40,30),S(tex(512,512,g=>{g.fillStyle='#d9d2c4';g.fillRect(0,0,512,512);for(let i=0;i<2600;i++){g.fillStyle=`rgba(${120+i%60},${110+i%50},${95+i%40},.35)`;g.fillRect((i*97)%512,(i*53)%512,3,3)}})),0,0,-6,false);sol.rotation.x=-Math.PI/2;
 function S(t,o={}){return new T.MeshStandardMaterial({map:t,roughness:.9,...o})}
 for(let k=0;k<14;k++){const d=add(new T.PlaneGeometry(1.6,.9),M('#b9b2a6',{roughness:.95}),0,.005,-2-k*1.2,false);d.rotation.x=-Math.PI/2}
 // arbres (cèdres sombres) de chaque côté
 for(let k=0;k<10;k++){const x=(k%2?1:-1)*(5+(k*1.3)%3),z=-4-k*2.2;add(new T.CylinderGeometry(.22,.3,4,8),M('#5a4030'),x,2,z);add(new T.ConeGeometry(1.6,5,10),M('#2f5a3c',{roughness:.9}),x,5.6,z)}
 // torii vermillon au fond
 const ver=M('#d2452a',{roughness:.55}),noir=M('#1d1a18');
 for(const x of [-2.4,2.4]){add(new T.CylinderGeometry(.24,.28,5.2,16),ver,x,2.6,-11);add(new T.CylinderGeometry(.3,.3,.4,16),noir,x,.2,-11)}
 B(6.4,.36,.5,ver,0,4.55,-11);const kasagi=B(7.6,.34,.6,noir,0,5.05,-11);B(.5,.6,.2,M('#1d1a18'),0,4.8,-10.7);
 // shimenawa (corde) + shide entre les piliers
 const corde=add(new T.CylinderGeometry(.12,.12,4.6,10),M('#d8b36a',{roughness:.95}),0,4.1,-10.8,false);corde.rotation.z=Math.PI/2;
 for(const x of [-1.2,0,1.2])add(new T.PlaneGeometry(.18,.5),M('#fbfbf8',{side:T.DoubleSide}),x,3.75,-10.75,false);
 // lanternes de pierre
 const lanterne=(x,z)=>{add(new T.CylinderGeometry(.18,.24,1.2,8),M('#9a968c'),x,.6,z);B(.6,.5,.6,M('#b8b3a8'),x,1.45,z);add(new T.ConeGeometry(.55,.4,4),M('#8e8a80'),x,1.9,z).rotation.y=Math.PI/4};
 lanterne(-3.4,-4);lanterne(3.4,-4);lanterne(-3.4,-8);lanterne(3.4,-8);
 // banderoles 謹賀新年 / 2027
 const ban=(x,txt)=>{B(.08,3.6,.08,M('#5a4030'),x,1.8,-5.2);add(new T.PlaneGeometry(.6,2.2),S(tex(120,440,g=>{g.fillStyle='#fbf4e4';g.fillRect(0,0,120,440);g.fillStyle='#c0392b';g.fillRect(0,0,120,18);g.fillStyle='#1d1a18';g.font=jp(86);g.textAlign='center';[...txt].forEach((c,j)=>g.fillText(c,60,110+j*100))}),{side:T.DoubleSide}),x+.36,2.5,-5.2,false)};
 ban(-4.6,'謹賀新年');ban(4.2,'初詣');
 // file d'attente au fond (personnes en aplats colorés, manteaux d'hiver)
 const cols=['#3d4a63','#7a4a3a','#5b6b4a','#2f3b52','#8a6a4a','#6a3f5a','#405a6a'];
 for(let i=0;i<26;i++){const x=-1.6+(i%4)*1.05+((i*7)%3)*.1,z=-6.2-Math.floor(i/4)*.75,h=1.5+((i*13)%5)*.06;
  add(new T.CapsuleGeometry(.22,h-.6,4,8),M(cols[i%cols.length],{roughness:.9}),x,(h-.2)/2,z);add(new T.SphereGeometry(.16,10,8),M('#e2b894'),x,h-.02,z);add(new T.SphereGeometry(.165,10,8,0,Math.PI*2,0,Math.PI/2),M('#1d1a18'),x,h+.02,z)}
 // stand d'amazake devant (à droite) : tente blanche et rouge, comptoir, deux marmites étiquetées
 const tente=new T.Group();tente.position.set(1.05,0,-1.55);s.add(tente);
 for(const x of [1.3])add(new T.CylinderGeometry(.05,.05,2.5,8),M('#8a8f96'),x,1.25,.2,false,tente);add(new T.CylinderGeometry(.05,.05,2.5,8),M('#8a8f96'),-1.3,1.25,-.6,false,tente);
 add(new T.BoxGeometry(2.8,.1,1.4),M('#ffffff'),0,2.5,-.2,false,tente);
 for(let k=0;k<7;k++)add(new T.PlaneGeometry(.4,.32),M(k%2?'#ffffff':'#d2452a',{side:T.DoubleSide}),-1.2+k*.4,2.3,.5,false,tente);
 add(new T.BoxGeometry(2.6,.9,.6),S(tex(256,64,g=>{g.fillStyle='#e8dcc4';g.fillRect(0,0,256,64);g.fillStyle='#d2452a';g.fillRect(0,0,256,10)})),0,.45,-.1,false,tente);
 // panneau 甘酒
 add(new T.PlaneGeometry(1.1,.5),S(tex(220,100,g=>{g.fillStyle='#fbf4e4';g.fillRect(0,0,220,100);g.strokeStyle='#d2452a';g.lineWidth=8;g.strokeRect(4,4,212,92);g.fillStyle='#1d1a18';g.font=jp(70);g.textAlign='center';g.fillText('甘酒',110,78)})),0,1.95,.52,false,tente);
 const puff=tex(128,128,g=>{const gr=g.createRadialGradient(64,64,4,64,64,62);gr.addColorStop(0,'rgba(255,255,255,.75)');gr.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=gr;g.fillRect(0,0,128,128)});
 const vap=[];
 [[-.42,'酒粕','#d2452a'],[.42,'米麹','#2f7a4f']].forEach(([x,lab,c])=>{add(new T.CylinderGeometry(.3,.27,.42,22),M('#8a8f96',{metalness:.55,roughness:.35}),x,1.11,-.15,false,tente);
  add(new T.PlaneGeometry(.62,.31),new T.MeshBasicMaterial({map:tex(160,80,g=>{g.fillStyle='#ffffff';g.fillRect(0,0,160,80);g.fillStyle=c;g.fillRect(0,0,160,12);g.fillStyle='#1d1a18';g.font=jp(48);g.textAlign='center';g.fillText(lab,80,64)})}),x,1.12,.16,false,tente);
  for(let k=0;k<4;k++){const sp=new T.Sprite(new T.SpriteMaterial({map:puff,transparent:true,depthWrite:false}));tente.add(sp);vap.push({sp,x,k})}});
 return {anime(t){
  vap.forEach(o=>{const u=((t*.4+o.k/4)%1);o.sp.position.set(o.x+Math.sin(u*6+o.k)*.06,1.35+u*.9,-.15);o.sp.material.opacity=(1-u)*.8;o.sp.scale.setScalar(.3+u*.6)});
 }};
};
