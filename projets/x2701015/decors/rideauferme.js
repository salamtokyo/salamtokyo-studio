export default ({T,s,r,M,add,B,RB,tex,spot})=>{
 s.background=new T.Color('#0c1018');s.fog=new T.Fog('#1a2230',8,28);r.toneMappingExposure=1.05;
 s.add(new T.HemisphereLight('#aab7cc','#2a2520',1.1));
 const jp=z=>`900 ${z}px "Noto Sans CJK JP",sans-serif`;

 // sol / trottoir sombre
 const trot=add(new T.PlaneGeometry(18,18),M('#3a3a3d',{roughness:.72,metalness:.08}),0,0,-5,false);trot.rotation.x=-Math.PI/2;
 for(let i=0;i<8;i++){const d=add(new T.PlaneGeometry(1.35,2.2),M(i%2?'#3f3f43':'#353538',{roughness:.8}),-4.2+i*1.2,.003,-1.2,false);d.rotation.x=-Math.PI/2}
 // bordure route
 B(18,.12,1.2,M('#5a5a5d',{roughness:.6}),0,.06,-7.6);add(new T.PlaneGeometry(18,6),M('#1b1e24',{roughness:.35,metalness:.2}),0,.001,-10,false).rotation.x=-Math.PI/2;
 // ligne route
 for(let k=0;k<6;k++)B(1.2,.01,.18,M('#c9c2a8'),-3.5+k*1.6,.01,-9.2);

 // façade du petit restaurant
 B(7.2,3.8,.2,M('#7a6a58',{roughness:.9}),0,1.9,-4.2);
 B(7.4,.18,.5,M('#5a4a3a',{roughness:.85}),0,3.75,-4.05);
 B(7.4,.1,.35,M('#8a7a68',{roughness:.85}),0,.05,-3.9);
 // mur latéral
 B(.2,3.8,6,M('#6a5e52',{roughness:.9}),-3.2,1.9,-2.0);
 B(.2,3.8,6,M('#6a5e52',{roughness:.9}),3.3,1.9,-2.0);

 // rideau métallique gris baissé
 const ridTex=tex(512,1024,g=>{g.fillStyle='#8a8f95';g.fillRect(0,0,512,1024);
  for(let y=0;y<1024;y+=18){const c=200+Math.floor(18*Math.sin(y*.7));g.fillStyle=`rgb(${c},${c+2},${c+6})`;g.fillRect(0,y,512,16);
   g.fillStyle='rgba(40,45,50,.25)';g.fillRect(0,y+14,512,2);g.fillStyle='rgba(255,255,255,.08)';g.fillRect(0,y+1,512,2)}
  // traces d'usure
  for(let i=0;i<220;i++){g.fillStyle=`rgba(40,40,40,${.02+Math.random()*.04})`;g.fillRect((i*73)%512,(i*137)%1024,20+((i*31)%60),2+((i*17)%6))}
  g.fillStyle='rgba(20,20,20,.12)';g.fillRect(0,0,512,40);g.fillRect(0,980,512,44);
 });
 const rideau=add(new T.PlaneGeometry(3.2,2.45),new T.MeshStandardMaterial({map:ridTex,roughness:.55,metalness:.45}),0,1.35,-3.98,false);
 // rails latéraux
 B(.12,2.6,.12,M('#6f747a',{metalness:.6,roughness:.35}),-1.66,1.35,-3.92);
 B(.12,2.6,.12,M('#6f747a',{metalness:.6,roughness:.35}),1.66,1.35,-3.92);
 B(3.45,.1,.16,M('#6a6f75',{metalness:.6,roughness:.35}),0,2.62,-3.92);
 // poignée bas
 B(.5,.08,.08,M('#5e6368',{metalness:.7,roughness:.3}),0,.22,-3.9);

 // affiche blanche scotchée "閉店しました"
 const aff=add(new T.PlaneGeometry(.95,.62),new T.MeshStandardMaterial({map:tex(512,340,g=>{
  g.fillStyle='#f6f3ee';g.fillRect(0,0,512,340);
  for(let i=0;i<1200;i++){g.fillStyle=`rgba(120,110,100,${Math.random()*.04})`;g.fillRect(Math.random()*512,Math.random()*340,2,2)}
  g.strokeStyle='#d8d2c8';g.lineWidth=4;g.strokeRect(18,18,476,304);
  g.fillStyle='#1d1d1d';g.font=jp(86);g.textAlign='center';g.textBaseline='middle';
  g.fillText('閉店しました',256,150);
  g.fillStyle='#b83a2a';g.font=jp(34);g.fillText('本日休業',256,250);
  g.fillStyle='rgba(0,0,0,.08)';g.fillRect(0,0,512,340);
 }) ,roughness:.92}),.15,1.45,-3.92,false);
 aff.rotation.z=-.03;
 // scotch
 for(const [x,y,rz] of [[-.28,.32,.12],[.28,.32,-.08],[-.26,-.31,-.06],[.27,-.3,.1]]){
  const sc=add(new T.PlaneGeometry(.18,.07),new T.MeshBasicMaterial({color:'#efe8d8',transparent:true,opacity:.45}),.15+x,1.45+y,-3.915,false);sc.rotation.z=rz;
 }

 // petite enseigne / auvent au-dessus
 RB(3.5,.28,.55,.04,M('#3c2f2a',{roughness:.8}),0,2.95,-3.8);
 const noren=tex(512,180,g=>{g.fillStyle='#6b4a3a';g.fillRect(0,0,512,180);g.fillStyle='#e8dcc8';g.font=jp(62);g.textAlign='center';g.fillText('小さな食堂',256,112);g.fillStyle='rgba(0,0,0,.2)';for(let x=0;x<512;x+=128)g.fillRect(x,0,4,180)});
 for(let k=0;k<4;k++){const p=add(new T.PlaneGeometry(.78,.42),new T.MeshStandardMaterial({map:noren,side:T.DoubleSide,roughness:.9}),-1.17+k*.78,2.62,-3.75,false);p.rotation.x=.08}
 // lanterne éteinte à côté
 const lan=add(new T.SphereGeometry(.18,20,16),new T.MeshStandardMaterial({color:'#d8d0c0',emissive:'#6a6050',emissiveIntensity:.08,roughness:.7}),-2.05,2.2,-3.7);lan.scale.y=1.25;
 B(.04,.35,.04,M('#444'),-2.05,2.5,-3.7);B(.18,.04,.18,M('#333'),-2.05,2.0,-3.7);

 // petite boîte à menus éteinte à gauche
 RB(.42,1.0,.12,.02,M('#5a4a3a'),-2.25,1.0,-3.75);
 const menu=add(new T.PlaneGeometry(.34,.82),new T.MeshStandardMaterial({map:tex(200,480,g=>{g.fillStyle='#1a1a1a';g.fillRect(0,0,200,480);g.fillStyle='#8a8478';g.font=jp(28);g.textAlign='center';['定食','カレー','うどん','そば'].forEach((t,i)=>g.fillText(t,100,90+i*90));g.strokeStyle='#555';g.lineWidth=4;g.strokeRect(12,12,176,456)}),roughness:.5,metalness:.1}),-2.25,1.0,-3.68,false);

 // climatiseur / bloc mural
 RB(.9,.35,.45,.03,M('#c8ccd0',{metalness:.3,roughness:.5}),2.2,2.45,-3.95);
 for(let i=0;i<4;i++)B(.7,.01,.02,M('#9aa0a5'),2.2,2.34+i*.05,-3.72);
 // tuyau
 B(.08,2.8,.08,M('#8a8f94',{metalness:.5,roughness:.4}),2.75,1.4,-3.9);

 // lampadaire rue (éclairage blafard)
 B(.12,3.4,.12,M('#4a4e54',{metalness:.6,roughness:.4}),2.7,1.7,-2.2);
 B(.7,.08,.12,M('#4a4e54',{metalness:.6,roughness:.4}),2.35,3.35,-2.2);
 RB(.55,.16,.32,.04,M('#9aa3ad',{metalness:.4,roughness:.35}),2.1,3.25,-2.2);
 const ampoule=add(new T.BoxGeometry(.4,.04,.22),new T.MeshStandardMaterial({color:'#f2f4ea',emissive:'#e8f0d8',emissiveIntensity:1.2}),2.1,3.16,-2.2);
 const lampLight=new T.SpotLight('#dfe8d0',42,12,Math.PI/4,.55,.8);lampLight.position.set(2.1,3.1,-2.2);lampLight.target.position.set(.2,0,-1.0);s.add(lampLight);s.add(lampLight.target);

 // cône de lumière au sol (flaque lumineuse)
 const cone=add(new T.CircleGeometry(1.8,36),new T.MeshBasicMaterial({color:'#d8e2c8',transparent:true,opacity:.07}),.7,.01,-1.4,false);cone.rotation.x=-Math.PI/2;

 // poubelle à côté
 add(new T.CylinderGeometry(.22,.25,.55,16),M('#4a5a62',{metalness:.3,roughness:.6}),2.45,.28,-2.8);
 add(new T.CylinderGeometry(.24,.24,.04,16),M('#3f4e56',{metalness:.3,roughness:.6}),2.45,.56,-2.8);

 // plante fanée dans un pot
 add(new T.CylinderGeometry(.18,.14,.3,14),M('#7a5a45'),-2.7,.15,-2.6);
 for(let i=0;i<7;i++){const f=add(new T.SphereGeometry(.16,10,8),M(i%2?'#5a6a45':'#6a7652'),-2.7+Math.cos(i*2.1)*.14,.45+i*.03,-2.6+Math.sin(i*2.1)*.12);f.scale.set(.4,1.1,.18);f.rotation.set(Math.sin(i)*.5,i,Math.cos(i)*-.6)}

 // câbles électriques
 const cablePts=[];for(let i=0;i<=20;i++){const x=-3.4+i*.34;cablePts.push(new T.Vector3(x,3.25-Math.sin(i/20*Math.PI)*.28,-3.5));}
 const cableGeo=new T.BufferGeometry().setFromPoints(cablePts);s.add(new T.Line(cableGeo,new T.LineBasicMaterial({color:'#2a2a2a'})));

 // arrière-plan: silhouettes de bâtiments lointains
 for(let k=0;k<8;k++){const h=4+((k*7)%5),x=-6+k*1.8;B(1.6,h,1.2,M(['#1a2230','#151c28','#202838'][k%3],{roughness:.95}),x,h/2,-10-(k%2)*1.2);
  for(let r=0;r<5;r++)for(let c=0;c<2;c++){if((k+r+c)%3===0){const w=add(new T.PlaneGeometry(.22,.28),new T.MeshBasicMaterial({color:'#cfd8a8',transparent:true,opacity:.18+.05*((r+c)%2)}),x-.3+c*.6,.8+r*.75,-9.35-(k%2)*1.2,false);}}
 }

 // panneau petit "CLOSED" au sol (optionnel détail) - une boîte à journaux
 RB(.35,.6,.3,.02,M('#55606a',{roughness:.7}),-1.9,.3,-2.4);
 B(.3,.02,.25,M('#6a7580'),-1.9,.62,-2.4);

 // ombre légère au sol sous auvent
 const om=add(new T.PlaneGeometry(3.6,1.8),new T.MeshBasicMaterial({color:'#000',transparent:true,opacity:.18}),0,.004,-3.0,false);om.rotation.x=-Math.PI/2;

 // lumière d'ambiance blafarde générale
 spot('#d7decc',18,2.2,3.5,1.5,.2,.8,-.8,.85,false);
 const fill=new T.PointLight('#8ea0b8',4,10,1.5);fill.position.set(-1.5,2.5,-1.5);s.add(fill);

 // animation: légère oscillation du scotch/affiche et clignotement faible de l'ampoule
 let t0=0;
 return {anime(t){
  t0=t;
  const flick=0.92+0.08*Math.sin(t*23)*Math.sin(t*7.3+1.2);
  ampoule.material.emissiveIntensity=1.1*flick;
  lampLight.intensity=40*flick;
  aff.rotation.z=-.03+Math.sin(t*1.6)*.004;
  aff.position.y=1.45+Math.sin(t*1.2)*.003;
 }};
};
