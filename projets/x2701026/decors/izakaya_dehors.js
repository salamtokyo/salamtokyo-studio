export default ({T,s,r,M,add,B,RB,tex,spot})=>{
 s.background=new T.Color('#101624');s.fog=new T.Fog('#101624',9,24);r.toneMappingExposure=1.15;
 s.add(new T.HemisphereLight('#8fa6d8','#20160f',.75));
 const jp=z=>`900 ${z}px "Noto Sans CJK JP",sans-serif`;
 const S=(t,o={})=>new T.MeshStandardMaterial({map:t,roughness:.75,...o});
 const bois=(a,b,w=1024,h=512,n=18)=>tex(w,h,g=>{g.fillStyle=a;g.fillRect(0,0,w,h);for(let i=0;i<n;i++){g.fillStyle=b;g.fillRect(i*w/n,0,4,h)}for(let i=0;i<220;i++){g.fillStyle='rgba(30,14,6,.06)';g.fillRect((i*73)%w,(i*131)%h,2,40+i%120)}});
 // rue pavée mouillée
 const sol=add(new T.PlaneGeometry(16,12),S(tex(512,512,g=>{g.fillStyle='#3b3a3f';g.fillRect(0,0,512,512);g.strokeStyle='rgba(15,15,20,.45)';g.lineWidth=3;for(let y=0;y<512;y+=40){for(let x=(y/40%2)*30;x<512;x+=60){g.strokeRect(x,y,60,40)}}for(let i=0;i<60;i++){g.fillStyle='rgba(255,170,90,.06)';g.fillRect((i*97)%512,(i*53)%512,40,6)}}),{roughness:.35,metalness:.15}),0,0,1,false);sol.rotation.x=-Math.PI/2;
 // façade en bois sombre
 B(9,4.2,.3,S(bois('#3a2418','#2a190f',1024,512,22),{roughness:.85}),0,2.1,-2.2);
 // toit / auvent
 const auvent=B(7.2,.16,1.2,M('#22262e',{roughness:.6}),0,3.05,-1.6);auvent.rotation.x=.22;
 for(let k=-3;k<=3;k++)B(.08,.1,1.25,M('#151820'),k*1.05,3.0,-1.55);
 // enseigne au-dessus de la porte
 const ens=add(new T.PlaneGeometry(2.6,.62),S(tex(520,124,g=>{g.fillStyle='#e9dcc0';g.fillRect(0,0,520,124);g.strokeStyle='#3a2418';g.lineWidth=10;g.strokeRect(5,5,510,114);g.fillStyle='#1d1a18';g.font=jp(84);g.textAlign='center';g.fillText('居酒屋',260,96)}),{roughness:.9}),0,3.45,-2.03,false);
 // porte coulissante éclairée (shoji)
 const shoji=tex(256,384,g=>{g.fillStyle='#ffd9a0';g.fillRect(0,0,256,384);g.strokeStyle='#4a2c1a';g.lineWidth=8;g.strokeRect(4,4,248,376);g.lineWidth=4;for(let x=64;x<256;x+=64){g.beginPath();g.moveTo(x,0);g.lineTo(x,384);g.stroke()}for(let y=64;y<384;y+=64){g.beginPath();g.moveTo(0,y);g.lineTo(256,y);g.stroke()}});
 for(const x of [-.62,.62]){add(new T.PlaneGeometry(1.2,2.3),new T.MeshStandardMaterial({map:shoji,emissive:'#ffb860',emissiveMap:shoji,emissiveIntensity:.75,roughness:.9}),x,1.15,-2.03,false)}
 // noren bleu marine en 3 pans : 居 酒 屋
 const noren=[];['居','酒','屋'].forEach((c,i)=>{const t=tex(160,300,g=>{g.fillStyle='#1f3b63';g.fillRect(0,0,160,300);g.fillStyle='#f4efe4';g.font=jp(110);g.textAlign='center';g.fillText(c,80,190);g.fillStyle='rgba(0,0,0,.15)';g.fillRect(0,0,160,14)});const n=add(new T.PlaneGeometry(.78,1.05),S(t,{side:T.DoubleSide,roughness:.95}),-.8+i*.8,2.08,-1.95,false);n.userData.swing=i;noren.push(n)});
 B(2.6,.05,.05,M('#5a3a24'),0,2.62,-1.95);
 // lanternes rouges 酒
 const lt=tex(256,256,g=>{g.fillStyle='#d8382a';g.fillRect(0,0,256,256);for(let y=20;y<256;y+=26){g.fillStyle='rgba(60,10,5,.25)';g.fillRect(0,y,256,3)}g.fillStyle='#1a0e0a';g.font=jp(120);g.textAlign='center';g.fillText('酒',128,170)});
 const lan=[];
 for(const x of [-1.95,1.95]){const c=new T.Group();c.position.set(x,2.35,-1.75);s.add(c);const l=add(new T.SphereGeometry(.36,24,18),new T.MeshStandardMaterial({map:lt,emissive:'#ff5a2a',emissiveMap:lt,emissiveIntensity:.8,roughness:.7}),0,0,0,false,c);l.scale.y=1.3;add(new T.CylinderGeometry(.16,.16,.06,16),M('#1a100b'),0,.47,0,false,c);add(new T.CylinderGeometry(.14,.14,.05,16),M('#1a100b'),0,-.47,0,false,c);const p=new T.PointLight('#ff8a4a',6,6,1.5);c.add(p);lan.push({c,l,p,ph:x})}
 // menu debout sur chevalet à côté de la porte
 const menu=add(new T.BoxGeometry(.6,.9,.04),S(tex(180,270,(g,w,h)=>{g.fillStyle='#1c1c1c';g.fillRect(0,0,w,h);g.fillStyle='#f3e9d2';g.font=jp(34);g.textAlign='center';g.fillText('本日の',w/2,60);g.fillText('おすすめ',w/2,104);g.font='26px "Noto Sans CJK JP"';['焼き鳥','枝豆','烏龍茶'].forEach((t,i)=>g.fillText(t,w/2,160+i*38))}),{roughness:.9}),-2.85,.75,-1.2);menu.rotation.y=.25;
 // plantes en pot et bacs de bière vides (déco de rue)
 for(const x of [2.7,3.1]){add(new T.CylinderGeometry(.22,.18,.4,16),M('#7a4a2c'),x,.2,-1.5);add(new T.SphereGeometry(.3,14,10),M('#3f7a4a',{roughness:.8}),x,.55,-1.5)}
 // lumière
 spot('#ffcf90',30,0,3.4,1.5,0,.9,-1.8,.8,true);
 const lune=new T.DirectionalLight('#9fb4e6',.55);lune.position.set(-4,6,4);s.add(lune);
 return {anime(t){
  lan.forEach(o=>{o.c.rotation.z=Math.sin(t*1.2+o.ph)*.05;o.p.intensity=5.6+Math.sin(t*2.1+o.ph)*.5});
  noren.forEach((n,i)=>{n.rotation.x=Math.sin(t*1.4+i*.8)*.05});
 }};
};
