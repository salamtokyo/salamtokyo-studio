export default ({T,s,r,M,add,B,RB,tex,spot})=>{
 s.background=new T.Color('#1a120d');s.fog=new T.Fog('#1a120d',7,22);r.toneMappingExposure=1.18;
 s.add(new T.HemisphereLight('#ffd8a8','#3a2418',1.0));
 const jp=z=>`900 ${z}px "Noto Sans CJK JP",sans-serif`;
 const bois=(a,b,w=1024,h=512,n=18,grain=.06)=>tex(w,h,g=>{g.fillStyle=a;g.fillRect(0,0,w,h);for(let i=0;i<n;i++){g.fillStyle=b;g.fillRect(i*w/n,0,3+i%2,h)}for(let i=0;i<260;i++){g.fillStyle=`rgba(40,18,8,${grain})`;g.fillRect((i*73)%w,(i*131)%h,2,40+i%120)}});
 const S=(t,o={})=>new T.MeshStandardMaterial({map:t,roughness:.72,...o});

 // sol béton sombre
 const sol=add(new T.PlaneGeometry(12,14),S(tex(512,512,g=>{g.fillStyle='#4a4542';g.fillRect(0,0,512,512);for(let i=0;i<1400;i++){g.fillStyle=`rgba(${20+i%30},${18+i%20},16,.08)`;g.fillRect((i*37)%512,(i*91)%512,3,3)}g.strokeStyle='rgba(20,16,14,.25)';g.lineWidth=4;for(let x=0;x<=512;x+=128){g.beginPath();g.moveTo(x,0);g.lineTo(x,512);g.stroke()}for(let y=0;y<=512;y+=128){g.beginPath();g.moveTo(0,y);g.lineTo(512,y);g.stroke()}}),{roughness:.92}),0,0,-1,false);sol.rotation.x=-Math.PI/2;

 // murs sombres et plafond
 const murS=S(bois('#5a3b28','#3f271a',1024,512,16,.05),{roughness:.85});
 add(new T.BoxGeometry(12,3.6,.12),murS,0,1.8,-4.2);
 add(new T.BoxGeometry(.12,3.6,10),S(bois('#4a3223','#352218',512,512,12,.05),{roughness:.88}),-3.3,1.8,-1);
 add(new T.BoxGeometry(.12,3.6,10),S(bois('#4a3223','#352218',512,512,12,.05),{roughness:.88}),3.3,1.8,-1);
 B(12,.12,10,M('#241813',{roughness:.9}),0,3.55,-1);
 for(let k=-4;k<=4;k++)B(.16,.1,10,M('#3b2618',{roughness:.8}),k*.95,3.45,-1);

 // comptoir en bois sombre
 RB(5.8,1.0,.72,.04,S(bois('#4a2f1f','#2f1d13',1024,256,26,.07),{roughness:.55}),0,.5,-1.55);
 RB(5.9,.08,.86,.03,S(bois('#6a4128','#4f2f1d',1024,128,10,.04),{roughness:.35,metalness:.05}),0,1.04,-1.53);
 // face avant comptoir
 B(5.7,.9,.06,S(bois('#3a2518','#2a1a11',1024,256,20,.06),{roughness:.7}),0,.45,-1.2);
 for(let k=0;k<6;k++)B(.08,.78,.06,M('#1f140f',{roughness:.8}),-2.2+k*.88,.45,-1.17);

 // étagères de bouteilles en arrière-plan
 const et=M('#3d281a',{roughness:.7});
 for(let e=0;e<3;e++){B(5.2,.06,.34,et,.1,1.35+e*.78,-3.85);B(5.2,.02,.36,S(bois('#6b432b','#55341f',512,64,12,.03),{roughness:.5}),.1,1.38+e*.78,-3.82)}
 B(.08,2.6,.4,et,-2.45,1.6,-3.85);B(.08,2.6,.4,et,2.65,1.6,-3.85);
 // bouteilles
 const bcols=['#1f6a3a','#7a2a1e','#b48a2a','#2f5f7a','#6b4a2c','#d8d2c8','#3f7a4a','#8a3b2e'];
 for(let e=0;e<3;e++){
  for(let k=0;k<14;k++){
   const h=.28+((k*7+e*3)%5)*.05, c=bcols[(k+e*2)%bcols.length];
   const x=-2.1+k*.34, y=1.41+e*.78;
   add(new T.CylinderGeometry(.055,.065,h,14),M(c,{roughness:.25,metalness:.15,transparent:c==='#d8d2c8',opacity:c==='#d8d2c8'?.55:1}),x,y+h/2,-3.84);
   add(new T.CylinderGeometry(.02,.03,.06,10),M('#2a1f18'),x,y+h+.03,-3.84);
   if(k%3===0){const l=add(new T.PlaneGeometry(.08,.05),new T.MeshBasicMaterial({map:tex(64,40,g=>{g.fillStyle='#f2ead8';g.fillRect(0,0,64,40);g.fillStyle='#8a2a1e';g.fillRect(0,0,64,10);g.fillStyle='#333';g.font='bold 16px sans-serif';g.textAlign='center';g.fillText('酒',32,30)})}),x,y+h*.45,-3.77,false);l.rotation.y=0}
  }
 }
 // grande affiche calligraphiée derrière
 const kakemono=add(new T.PlaneGeometry(1.2,1.8),S(tex(256,384,g=>{g.fillStyle='#efe2c8';g.fillRect(0,0,256,384);g.strokeStyle='#5a3a24';g.lineWidth=10;g.strokeRect(10,10,236,364);g.fillStyle='#1d1a18';g.font=jp(86);g.textAlign='center';['居','酒','屋'].forEach((c,i)=>g.fillText(c,128,120+i*100));g.fillStyle='#b03020';g.beginPath();g.arc(210,330,18,0,7);g.fill();g.fillStyle='#efe2c8';g.font=jp(18);g.fillText('味',210,336)}),{roughness:.95}),0,2.45,-4.13,false);

 // menus calligraphiés à la main collés au mur
 const menus=[
  {t:['本日','おすすめ'],c:'#f4e6c8',ink:'#2a1a10',w:180,h:260,x:-2.2,y:2.35},
  {t:['枝豆','唐揚げ','焼き鳥'],c:'#efe0bf',ink:'#2a1a10',w:180,h:280,x:-1.45,y:2.25},
  {t:['烏龍茶','緑茶','ジュース'],c:'#f7ecd6',ink:'#1f4a2a',w:170,h:260,x:1.75,y:2.35},
  {t:['梅酒','注意!'],c:'#f6e4bf',ink:'#a22a1f',w:150,h:220,x:2.35,y:2.2}
 ];
 menus.forEach((m,i)=>{
  const p=add(new T.PlaneGeometry(m.w/180*.42,m.h/220*.6),S(tex(m.w,m.h,(g,w,h)=>{
   g.fillStyle=m.c;g.fillRect(0,0,w,h);
   g.strokeStyle='rgba(80,50,20,.2)';g.lineWidth=3;g.strokeRect(6,6,w-12,h-12);
   g.fillStyle=m.ink;g.font=jp(m.t.length>2?30:42);g.textAlign='center';
   m.t.forEach((line,j)=>g.fillText(line,w/2,62+j*(m.t.length>2?52:74)));
   for(let k=0;k<20;k++){g.fillStyle='rgba(90,60,30,.05)';g.fillRect((k*37)%w,(k*53)%h,40,2)}
  }),{roughness:.95}),m.x,m.y,-4.12,false);
  p.rotation.z=(i%2?-.03:.03);
 });

 // petites tables basses et tabourets
 const table=(x,z)=>{RB(.72,.05,.52,.02,S(bois('#6b4328','#4e2f1c',512,256,10,.05),{roughness:.5}),x,.42,z);for(const[dx,dz]of[[-.3,-.2],[.3,-.2],[-.3,.2],[.3,.2]])B(.05,.4,.05,M('#3a2417'),x+dx,.2,z+dz);
  add(new T.CylinderGeometry(.09,.07,.03,18),M('#e8e0d0',{roughness:.35}),x-.12,.46,z-.05);add(new T.CylinderGeometry(.06,.05,.09,16),M('#2f5a3a',{roughness:.3}),x+.16,.49,z+.08);
 };
 const stool=(x,z)=>{add(new T.CylinderGeometry(.2,.17,.05,20),S(bois('#7a4b2c','#5a341e',256,128,8,.04),{roughness:.55}),x,.42,z);for(let k=0;k<4;k++){const a=k*Math.PI/2+Math.PI/4;const leg=add(new T.CylinderGeometry(.025,.02,.42,8),M('#4a2e1d'),x+Math.cos(a)*.11,.21,z+Math.sin(a)*.11);leg.rotation.z=Math.cos(a)*.12;leg.rotation.x=-Math.sin(a)*.12}};
 table(-1.9,-2.7);stool(-2.35,-2.55);stool(-1.45,-2.55);stool(-1.9,-2.15);
 table(1.9,-2.9);stool(1.45,-2.75);stool(2.35,-2.75);

 // tabourets au comptoir
 for(const x of[-1.75,-.95,.7,1.8]){add(new T.CylinderGeometry(.2,.18,.06,24),S(bois('#6a4026','#4f2d19',256,128,8,.04),{roughness:.55}),x,.62,-.7);add(new T.CylinderGeometry(.035,.035,.58,10),M('#3a2a22'),x,.29,-.7);add(new T.CylinderGeometry(.19,.21,.03,24),M('#2a2020'),x,.02,-.7)}

 // bols/verres sur comptoir
 const bol=(x,z)=>{const g=new T.Group();g.position.set(x,1.08,z);s.add(g);add(new T.CylinderGeometry(.11,.07,.09,20),M('#2e3a2f',{roughness:.4}),0,.05,0,true,g);add(new T.CylinderGeometry(.1,.1,.008,20),M('#d4c8a8',{roughness:.5}),0,.095,0,false,g)};
 bol(-.95,-1.45);bol(1.8,-1.48);
 const verre=(x,z)=>{const g=new T.Group();g.position.set(x,1.08,z);s.add(g);add(new T.CylinderGeometry(.06,.05,.16,16),new T.MeshPhysicalMaterial({color:'#dce8d8',transparent:true,opacity:.35,roughness:.1,metalness:0}),0,.08,0,true,g);add(new T.CylinderGeometry(.055,.045,.1,16),M('#b8d49a',{transparent:true,opacity:.55,roughness:.2}),0,.06,0,false,g)};
 verre(-.5,-1.35);verre(.2,-1.58);

 // noren à l'entrée (côté droit)
 for(let k=0;k<4;k++){const n=add(new T.PlaneGeometry(.42,.95),new T.MeshStandardMaterial({map:tex(128,320,(g,w,h)=>{g.fillStyle='#6b2320';g.fillRect(0,0,w,h);for(let y=0;y<h;y+=18){g.fillStyle='rgba(0,0,0,.08)';g.fillRect(0,y,w,2)}g.fillStyle='#f2dfbf';g.font=jp(58);g.textAlign='center';g.fillText('味自慢'[k]||'',w/2,170);g.fillStyle='#2a1a14';g.fillRect(0,0,w,18)}),side:T.DoubleSide,roughness:.95}),2.5-k*.44,2.9,-1.8);n.userData.swing=k}

 // lanternes en papier rouge suspendues
 const lan=[];const ltex=tex(256,320,(g,w,h)=>{const gr=g.createLinearGradient(0,0,0,h);gr.addColorStop(0,'#e24a2d');gr.addColorStop(.5,'#d73722');gr.addColorStop(1,'#b82a1b');g.fillStyle=gr;g.fillRect(0,0,w,h);g.strokeStyle='rgba(60,10,5,.22)';g.lineWidth=4;for(let y=16;y<h;y+=28){g.beginPath();g.moveTo(0,y);g.lineTo(w,y);g.stroke()}g.fillStyle='#1d100d';g.font=jp(72);g.textAlign='center';g.fillText('酒',w/2,145);g.fillText('処',w/2,225);g.fillStyle='#2a1a14';g.fillRect(0,0,w,18);g.fillRect(0,h-18,w,18)});
 const lantern=(x,y,z,sc=1)=>{const c=new T.Group();c.position.set(x,y,z);s.add(c);add(new T.CylinderGeometry(.015,.015,.5,8),M('#2a1a14'),0,.45,0,false,c);const l=add(new T.SphereGeometry(.28*sc,24,18),new T.MeshStandardMaterial({map:ltex,emissive:'#ff6a3a',emissiveMap:ltex,emissiveIntensity:.7,roughness:.7}),0,0,0,false,c);l.scale.y=1.25;const lb=add(new T.CylinderGeometry(.12*sc,.12*sc,.05,16),M('#1e140f'),0,.36*sc,0,false,c);add(new T.CylinderGeometry(.1*sc,.1*sc,.04,16),M('#1e140f'),0,-.36*sc,0,false,c);const p=new T.PointLight('#ff9a5a',4.5,4.5,1.6);p.position.set(0,-.05,0);c.add(p);lan.push({c,l,p,ph:x*2.1})};
 lantern(-1.5,2.72,-1.25,.95);lantern(0,2.78,-1.45,1.05);lantern(1.6,2.7,-1.2,.95);lantern(-.7,2.55,-2.8,.75);

 // lumière chaude tamisée
 spot('#ffcc88',40,0,3.2,2.4,0,.8,-1.2,.85,true);
 spot('#ffb06a',28,-1.8,3.0,-1.2,-.8,.8,-2.2,.9,true);
 spot('#ffb06a',24,2.0,3.0,-1.0,1.2,.8,-2.0,.9,true);
 const fill=new T.PointLight('#ffb97a',1.8,8,1.8);fill.position.set(0,2.2,.5);s.add(fill);

 // petit détail: menu debout sur comptoir
 const stand=add(new T.BoxGeometry(.22,.32,.02),S(tex(128,180,(g,w,h)=>{g.fillStyle='#f5e8c8';g.fillRect(0,0,w,h);g.fillStyle='#b22a1f';g.font='bold 28px sans-serif';g.textAlign='center';g.fillText('おすすめ',w/2,55);g.fillStyle='#2a1a10';g.font='22px sans-serif';g.fillText('烏龍茶',w/2,110);g.fillText('¥400',w/2,145)}),{roughness:.9}),.6,1.22,-1.35);
 stand.rotation.x=-.18;

 // vapeur légère près du fond (cuisine imaginaire)
 const steam=[];const st=tex(64,64,g=>{const q=g.createRadialGradient(32,32,2,32,32,30);q.addColorStop(0,'rgba(255,240,220,.35)');q.addColorStop(1,'rgba(255,240,220,0)');g.fillStyle=q;g.fillRect(0,0,64,64)});
 for(let k=0;k<5;k++){const sp=new T.Sprite(new T.SpriteMaterial({map:st,transparent:true,opacity:.35,depthWrite:false}));sp.position.set(.1+k*.08,1.6,-3.4);sp.scale.set(.35,.35,1);s.add(sp);steam.push({sp,k});}

 return {anime(t){
  lan.forEach(o=>{o.c.rotation.z=Math.sin(t*1.1+o.ph)*.04;o.p.intensity=4.2+Math.sin(t*2.3+o.ph)*.35;o.l.material.emissiveIntensity=.62+Math.sin(t*2.0+o.ph)*.08});
  steam.forEach(({sp,k})=>{const u=(t*.18+k/5)%1;sp.position.y=1.45+u*.9;sp.position.x=.05+Math.sin(t*.7+k)*.06;sp.material.opacity=.28*Math.sin(Math.PI*u);sp.scale.setScalar(.25+u*.45)});
  // léger balancement noren
  s.traverse(o=>{if(o.userData&&o.userData.swing!==undefined){o.rotation.x=Math.sin(t*1.3+o.userData.swing*.7)*.03;o.position.z=-1.8+Math.abs(Math.sin(t*1.3+o.userData.swing*.7))*.01}});
 }};
};
