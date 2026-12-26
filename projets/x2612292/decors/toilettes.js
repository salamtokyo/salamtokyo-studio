export default ({T,s,r,M,add,B,RB,tex,spot})=>{
 s.background=new T.Color('#e9f0f2');r.toneMappingExposure=1.22;
 s.add(new T.HemisphereLight('#ffffff','#d7dde2',1.85));
 const jp=z=>`900 ${z}px "Noto Sans CJK JP",sans-serif`;

 const tile=tex(512,512,g=>{
  g.fillStyle='#f5f8fa';g.fillRect(0,0,512,512);
  g.strokeStyle='rgba(190,205,215,.75)';g.lineWidth=4;
  for(let y=0;y<=512;y+=128){g.beginPath();g.moveTo(0,y);g.lineTo(512,y);g.stroke()}
  for(let x=0;x<=512;x+=128){g.beginPath();g.moveTo(x,0);g.lineTo(x,512);g.stroke()}
  g.strokeStyle='rgba(255,255,255,.7)';g.lineWidth=2;
  for(let y=8;y<=512;y+=128){g.beginPath();g.moveTo(0,y);g.lineTo(512,y);g.stroke()}
  for(let i=0;i<1200;i++){g.fillStyle=i%3?'rgba(255,255,255,.18)':'rgba(180,195,205,.06)';g.fillRect((i*73)%512,(i*151)%512,2,2)}
 });tile.wrapS=tile.wrapT=T.RepeatWrapping;tile.repeat.set(6,3);
 B(8,3.4,.12,M('#f7fafb'),0,1.7,-4.6);
 add(new T.PlaneGeometry(8,3.4),new T.MeshStandardMaterial({map:tile,roughness:.18,metalness:.05}),0,1.7,-4.53,false);
 B(.12,3.4,10,M('#eef3f5'),-3.2,1.7,-.2);B(.12,3.4,10,M('#eef3f5'),3.2,1.7,-.2);
 B(8,.12,10,M('#f6f9fb'),0,3.35,-.2);

 const floor=tex(512,512,g=>{
  g.fillStyle='#d7dadd';g.fillRect(0,0,512,512);
  g.strokeStyle='#b9c0c6';g.lineWidth=4;
  for(let i=0;i<=512;i+=128){g.beginPath();g.moveTo(i,0);g.lineTo(i,512);g.stroke();g.beginPath();g.moveTo(0,i);g.lineTo(512,i);g.stroke()}
  for(let i=0;i<1500;i++){g.fillStyle=i%2?'rgba(255,255,255,.08)':'rgba(90,100,110,.07)';g.fillRect((i*89)%512,(i*137)%512,3,3)}
 });floor.wrapS=floor.wrapT=T.RepeatWrapping;floor.repeat.set(5,6);
 const fl=add(new T.PlaneGeometry(10,12),new T.MeshStandardMaterial({map:floor,roughness:.35,metalness:.03}),0,0,-.8,false);fl.rotation.x=-Math.PI/2;

 // miroir
 add(new T.PlaneGeometry(4.4,1.25),new T.MeshStandardMaterial({color:'#dce9ef',roughness:.06,metalness:.55}),-.2,2.0,-4.5,false);
 B(4.52,.05,.05,M('#cfd8de'),-.2,2.65,-4.48);B(4.52,.05,.05,M('#cfd8de'),-.2,1.35,-4.48);B(.05,1.35,.05,M('#cfd8de'),-2.44,2.0,-4.48);B(.05,1.35,.05,M('#cfd8de'),2.04,2.0,-4.48);

 // néons
 const lamps=[];
 for(const x of[-1.5,.1,1.7]){B(1.25,.1,.34,M('#dfe7ea'),x,3.05,-2.2);const l=add(new T.BoxGeometry(1.1,.04,.24),new T.MeshBasicMaterial({color:'#fbffff'}),x,3.0,-2.2,false);lamps.push(l)}
 for(const x of[-1.2,.8]){const p=add(new T.SphereGeometry(.05,12,12),new T.MeshStandardMaterial({color:'#dfe8eb',emissive:'#eefcff',emissiveIntensity:.4}),x,2.92,-3.7);lamps.push(p)}

 // panneau TOILETTES
 const sign=tex(512,220,g=>{
  g.fillStyle='#1f63c7';g.fillRect(0,0,512,220);
  g.fillStyle='#ffffff';g.font=jp(86);g.textAlign='center';g.textBaseline='middle';g.fillText('トイレ',256,82);
  g.font='700 34px "Noto Sans CJK JP",sans-serif';g.fillText('RESTROOM',256,160);
  g.strokeStyle='rgba(255,255,255,.35)';g.lineWidth=6;g.strokeRect(16,16,480,188);
 });
 B(1.6,.7,.05,M('#d7dde2'),2.0,2.7,-4.48);add(new T.PlaneGeometry(1.5,.62),new T.MeshBasicMaterial({map:sign}),2.0,2.7,-4.45,false);

 // rangée de 3 lavabos blancs
 for(const x of[-1.7,-.2,1.3]){
  const g=new T.Group();g.position.set(x,0,-3.55);s.add(g);
  // plan vasque
  RB(.78,.06,.46,.02,M('#eef1f3',{roughness:.18,metalness:.05}),0,.84,0,g);
  // vasque
  RB(.56,.2,.36,.08,M('#fbfcfd',{roughness:.12,metalness:.05}),0,.88,.02,g);
  RB(.46,.12,.28,.06,M('#eef3f5',{roughness:.18,metalness:.03}),0,.88,.04,g);
  // bonde
  add(new T.CylinderGeometry(.045,.06,.12,12),M('#c8d3d8',{metalness:.7,roughness:.2}),0,.84,-.06,false,g);
  // colonne
  B(.16,.78,.2,M('#f3f5f7'),0,.39,-.04,g);
  // robinet
  B(.05,.18,.05,M('#c6d0d6',{metalness:.75,roughness:.2}),0,1.02,-.17,g);
  B(.2,.04,.05,M('#c6d0d6',{metalness:.75,roughness:.2}),0,1.12,-.14,g);
  add(new T.CylinderGeometry(.018,.018,.05,10),M('#aeb8bf',{metalness:.8,roughness:.2}),0,1.1,-.08,false,g);
  // capteur
  add(new T.CircleGeometry(.012,16),new T.MeshBasicMaterial({color:'#6fd0ff'}),0,1.1,-.115,false,g);
  // dosseret
  B(.78,.45,.04,M('#f2f6f8',{roughness:.15}),0,1.08,-.21,g);
 }

 // tuyau/ligne sous les lavabos
 B(3.6,.06,.05,M('#d2d9dd',{metalness:.2,roughness:.4}),-.2,.12,-3.78);

 // distributeur savon moussant
 RB(.2,.38,.13,.02,M('#f2f4f5'),-2.6,1.4,-4.35);B(.2,.06,.13,M('#2ea9a0'),-2.6,1.6,-4.35);
 add(new T.PlaneGeometry(.13,.09),new T.MeshBasicMaterial({map:tex(128,80,g=>{g.fillStyle='#fff';g.fillRect(0,0,128,80);g.fillStyle='#2ea9a0';g.font='700 24px sans-serif';g.textAlign='center';g.fillText('SOAP',64,48)})}),-2.6,1.4,-4.28,false);
 B(.04,.08,.04,M('#d2d8dc'),-2.6,1.2,-4.31);
 // petite mousse sur le bord du lavabo gauche
 add(new T.SphereGeometry(.05,12,10),M('#f4fbff',{roughness:.5}),-1.45,.98,-3.42).scale.set(1.2,.6,1);

 // sèche-mains automatique gris
 RB(.44,.52,.2,.03,M('#b7c0c6',{metalness:.5,roughness:.35}),2.6,1.48,-4.36);
 RB(.38,.2,.12,.02,M('#8f9aa3',{metalness:.6,roughness:.25}),2.6,1.28,-4.3);
 add(new T.PlaneGeometry(.26,.05),new T.MeshBasicMaterial({color:'#7bd6ff'}),2.6,1.58,-4.255,false);
 add(new T.PlaneGeometry(.2,.12),new T.MeshBasicMaterial({map:tex(128,80,g=>{g.fillStyle='#9aa5ae';g.fillRect(0,0,128,80);g.fillStyle='#eaf7ff';g.font='700 18px sans-serif';g.textAlign='center';g.fillText('AIR',64,48)})}),2.6,1.42,-4.255,false);

 // porte battante avec hublot
 const doorG=new T.Group();doorG.position.set(-2.9,0,-1.0);doorG.rotation.y=-.2;s.add(doorG);
 RB(1.05,2.35,.08,.02,M('#eceff2',{roughness:.35}),0,1.18,0,doorG);
 RB(1.0,2.25,.06,.02,M('#f7f9fb',{roughness:.25}),0,1.18,.015,doorG);
 add(new T.CircleGeometry(.18,28),new T.MeshStandardMaterial({color:'#cfe3ee',roughness:.08,metalness:.2,transparent:true,opacity:.75}),0,1.62,.05,false,doorG);
 add(new T.TorusGeometry(.18,.02,10,28),M('#aebac3'),0,1.62,.051,false,doorG).rotation.x=0;
 B(.28,.05,.06,M('#b9c3ca',{metalness:.7,roughness:.2}),.32,1.05,.06,doorG);
 B(.05,.55,.02,M('#c8d2d8'),.5,1.05,.055,doorG);
 B(.18,.32,.012,M('#dce3e8'),-.28,1.1,.05,doorG); // plaque poussoir
 // charnières
 for(const y of[.55,1.8])B(.04,.12,.03,M('#bfc8ce',{metalness:.7,roughness:.25}),-.5,y,.01,doorG);

 // poubelle en inox
 const bin=new T.Group();bin.position.set(2.35,0,-3.35);s.add(bin);
 add(new T.CylinderGeometry(.17,.15,.44,20,1,true),new T.MeshStandardMaterial({color:'#c7ced3',metalness:.85,roughness:.25,side:T.DoubleSide}),0,.22,0,false,bin);
 add(new T.CylinderGeometry(.155,.155,.01,20),M('#9ea8b0',{metalness:.7,roughness:.3}),0,.02,0,false,bin);
 add(new T.TorusGeometry(.17,.015,10,24),M('#b8c2c9',{metalness:.8,roughness:.25}),0,.44,0,false,bin).rotation.x=Math.PI/2;
 B(.22,.025,.2,M('#c2cace',{metalness:.8,roughness:.25}),0,.46,0,bin);
 // sac visible
 add(new T.CircleGeometry(.13,20),M('#dfe5e8'),0,.4,0,false,bin).rotation.x=-Math.PI/2;

 // crochet vide sur le mur
 const hook=new T.Group();hook.position.set(2.95,1.45,-2.6);hook.rotation.y=-Math.PI/2;s.add(hook);
 add(new T.CylinderGeometry(.04,.04,.02,16),M('#c7ced3',{metalness:.8,roughness:.25}),0,0,0,false,hook).rotation.x=Math.PI/2;
 add(new T.TorusGeometry(.055,.012,10,20,Math.PI),M('#b8c2c9',{metalness:.8,roughness:.25}),0,-.01,.035,false,hook);

 // reflet sol propre
 const shine=add(new T.CircleGeometry(.38,28),new T.MeshBasicMaterial({color:'#ffffff',transparent:true,opacity:.08}),-.2,.011,-2.0,false);shine.rotation.x=-Math.PI/2;

 // goutte qui tombe (animation)
 const drop=add(new T.SphereGeometry(.025,10,10),new T.MeshStandardMaterial({color:'#cfe8f5',roughness:.05,metalness:.2,transparent:true,opacity:.9}),-.2,1.06,-3.45,false);
 drop.visible=false;

 // petit panneau etiquette maintenance discret
 B(.35,.18,.01,M('#f4f4f0'),-1.0,2.7,-4.52);add(new T.PlaneGeometry(.28,.12),new T.MeshBasicMaterial({map:tex(128,64,g=>{g.fillStyle='#f8f8f4';g.fillRect(0,0,128,64);g.fillStyle='#4a8a5a';g.font='700 18px sans-serif';g.textAlign='center';g.fillText('CLEAN',64,40)})}),-1.0,2.7,-4.51,false);

 spot('#ffffff',42,-.4,3.15,1.8,0,.8,-1.2,.9,true);
 spot('#f2fbff',20,1.8,3.0,1.2,1.5,.8,-1.2,.8,false);
 const glow=new T.PointLight('#f4fdff',.9,8,2);glow.position.set(0,2.8,-2.2);s.add(glow);

 return {anime(t){
  lamps.forEach((l,i)=>{if(l.material&&l.material.emissiveIntensity!==undefined)l.material.emissiveIntensity=.35+.05*Math.sin(t*2+i)});
  const c=(t%3.5);
  if(c<.5){drop.visible=true;drop.position.set(-.2,1.06-c*1.75,-3.45);drop.scale.y=1+c*.8;drop.material.opacity=.9-c*1.2}
  else {drop.visible=false}
  doorG.rotation.y=-.2+Math.sin(t*.35)*.012;
  glow.intensity=.85+.08*Math.sin(t*1.7);
 }};
};
