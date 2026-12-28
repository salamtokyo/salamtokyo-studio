export default ({T,s,r,M,add,B,RB,tex,spot})=>{
 s.background=new T.Color('#0a0e28');s.fog=new T.Fog('#151a3e',10,32);r.toneMappingExposure=1.4;
 s.add(new T.HemisphereLight('#9fb0ff','#3a2345',1.15));
 const jp=z=>`900 ${z}px "Noto Sans CJK JP",sans-serif`;
 const lum=t=>new T.MeshBasicMaterial({map:t,side:T.DoubleSide});
 const pt=(c,i,d,x,y,z)=>{const l=new T.PointLight(c,i,d,1.5);l.position.set(x,y,z);s.add(l);return l};
 const P=(w,h,t,x,y,z,ry=0,p=s)=>{const m=add(new T.PlaneGeometry(w,h),lum(t),x,y,z,false,p);m.rotation.y=ry;return m};
 const pave=tex(512,512,g=>{g.fillStyle='#2a2a3a';g.fillRect(0,0,512,512);for(let i=0;i<4;i++)for(let j=0;j<4;j++){g.fillStyle=(i+j)%2?'#313044':'#262637';g.fillRect(i*128+3,j*128+3,122,122);g.fillStyle='rgba(255,220,180,.06)';g.fillRect(i*128+8,j*128+8,110,12)}for(let k=0;k<260;k++){g.fillStyle=k%3?'rgba(255,190,140,.05)':'rgba(90,180,255,.07)';g.fillRect((k*83)%512,(k*149)%512,6+k%14,2+k%6)}});
 pave.wrapS=pave.wrapT=T.RepeatWrapping;pave.repeat.set(4,3);
 const sol=add(new T.PlaneGeometry(9,6.4),new T.MeshStandardMaterial({map:pave,roughness:.3,metalness:.3}),0,0,-0.4,false);sol.rotation.x=-Math.PI/2;
 const route=tex(512,512,g=>{g.fillStyle='#141726';g.fillRect(0,0,512,512);for(let k=0;k<40;k++){const c=['rgba(255,79,139,.22)','rgba(56,224,255,.2)','rgba(255,210,61,.18)','rgba(255,255,255,.06)'][k%4];g.fillStyle=c;g.fillRect((k*61)%512,0,4+k%20,512)}for(let k=0;k<300;k++){g.fillStyle=k%2?'rgba(255,255,255,.06)':'rgba(0,0,0,.2)';g.fillRect((k*97)%512,(k*173)%512,3+k%9,2+k%5)}});
 route.wrapS=route.wrapT=T.RepeatWrapping;route.repeat.set(3,3);
 const ch=add(new T.PlaneGeometry(26,14),new T.MeshStandardMaterial({map:route,roughness:.2,metalness:.45}),0,-0.16,-10,false);ch.rotation.x=-Math.PI/2;
 B(4.4,.14,.2,M('#8b8894',{roughness:.6}),-1.9,-.07,-3.18);
 B(4.4,.02,.04,M('#d9d8df'),-1.9,.01,-3.08);
 const fer=M('#1f2636',{metalness:.8,roughness:.28});
 for(const y of[.42,.92])B(4.2,.035,.035,fer,-1.9,y,-3.14);
 for(let x=-3.9;x<=.15;x+=.55){B(.03,.96,.03,fer,x,.46,-3.14);add(new T.SphereGeometry(.028,8,8),M('#c9a25a',{metalness:.7,roughness:.3}),x,.96,-3.14,false)}
 const mur=M('#2c2539',{roughness:.9});
 B(4.0,4.2,.24,mur,2.1,2.1,-3.6);
 B(4.0,.14,.35,M('#543a30'),2.1,.07,-3.42);
 B(4.0,.9,.06,M('#4e3428'),2.1,.45,-3.45);
 for(let k=0;k<16;k++)B(.025,.86,.02,M('#3a261d'),.2+k*.25,.45,-3.41);
 const inter=tex(256,384,g=>{const q=g.createLinearGradient(0,0,0,384);q.addColorStop(0,'#ffe2a8');q.addColorStop(1,'#9a5a2d');g.fillStyle=q;g.fillRect(0,0,256,384);g.fillStyle='#5c3520';g.fillRect(0,236,256,148);g.fillStyle='#3a2014';g.fillRect(18,252,220,18);for(let i=0;i<6;i++){g.fillStyle=['#d8b062','#a8483a','#5e936c','#e8d8b0'][i%4];g.fillRect(24+i*36,204,24,34)}g.fillStyle='rgba(255,240,190,.9)';g.beginPath();g.arc(128,76,22,0,7);g.fill();g.strokeStyle='#4a2c1a';g.lineWidth=5;g.beginPath();g.moveTo(128,0);g.lineTo(128,54);g.stroke()});
 B(1.0,2.05,.08,M('#1c1520'),.65,1.03,-3.44);
 P(.88,1.9,inter,.65,1.02,-3.38);
 B(.94,.06,.1,M('#7a5238'),.65,2.07,-3.36);B(.06,2.0,.1,M('#7a5238'),.16,1.02,-3.36);B(.06,2.0,.1,M('#7a5238'),1.14,1.02,-3.36);
 B(.02,.9,.02,M('#d8d2c0',{metalness:.7}),1.03,1.0,-3.32);
 add(new T.PlaneGeometry(.86,1.86),new T.MeshStandardMaterial({color:'#ffe9c8',transparent:true,opacity:.16,roughness:.12,metalness:.2}),.65,1.02,-3.34,false);
 P(1.35,1.25,inter,2.1,1.48,-3.44);B(1.42,.07,.1,M('#7a5238'),2.1,2.14,-3.4);B(1.42,.07,.1,M('#7a5238'),2.1,.82,-3.4);B(.07,1.35,.1,M('#7a5238'),1.4,1.48,-3.4);B(.07,1.35,.1,M('#7a5238'),2.8,1.48,-3.4);B(.04,1.3,.05,M('#7a5238'),2.1,1.48,-3.39);
 const aw=new T.Group();aw.position.set(2.1,2.55,-2.95);aw.rotation.x=.16;s.add(aw);
 B(4.0,.06,1.15,M('#f4e6cf'),0,0,0,aw);
 for(let k=0;k<16;k++)B(.25,.065,1.16,M(k%2?'#b83c3c':'#f2e6d2'),-1.875+k*.25,.005,0,aw);
 for(let k=0;k<16;k++)B(.25,.26,.03,M(k%2?'#b83c3c':'#f2e6d2'),-1.875+k*.25,-.13,.58,aw);
 B(4.05,.05,.05,M('#2a2026'),0,-.01,.6,aw);
 for(let k=0;k<3;k++){const t=tex(180,200,(g,w,h)=>{g.fillStyle='#1d3c63';g.fillRect(0,0,w,h);g.fillStyle='#fff3d8';g.font=jp(112);g.textAlign='center';g.fillText(['喫','茶','♨'][k],w/2,148)});const n=add(new T.PlaneGeometry(.32,.42),new T.MeshStandardMaterial({map:t,side:T.DoubleSide,roughness:.9}),.33+k*.32,2.2,-3.26);n.rotation.z=.015*(k-1)}
 const cho=tex(256,256,(g,w,h)=>{g.fillStyle='#e04830';g.fillRect(0,0,w,h);g.strokeStyle='rgba(90,10,10,.35)';g.lineWidth=4;for(let y=12;y<h;y+=28){g.beginPath();g.moveTo(0,y);g.lineTo(w,y);g.stroke()}g.fillStyle='#fff3d0';g.font=jp(96);g.textAlign='center';g.fillText('珈琲',w/2,158)});
 const lanternGrp=new T.Group();lanternGrp.position.set(.12,2.25,-3.15);s.add(lanternGrp);
 B(.02,.42,.02,fer,0,.29,0,lanternGrp);
 const chochin=add(new T.SphereGeometry(.18,24,16),new T.MeshStandardMaterial({map:cho,emissive:'#ff6a35',emissiveIntensity:.75,emissiveMap:cho}),0,0,0,true,lanternGrp);chochin.scale.y=1.28;
 add(new T.CylinderGeometry(.09,.09,.035,16),M('#241c1c'),0,.24,0,false,lanternGrp);add(new T.CylinderGeometry(.09,.09,.035,16),M('#241c1c'),0,-.24,0,false,lanternGrp);
 const amp=[],wire=[];for(let k=0;k<12;k++){const u=k/11,x=-3.4+u*4.8,y=2.72-.38*Math.sin(Math.PI*u),z=-2.85+.15*u;wire.push([x,y,z]);const m=add(new T.SphereGeometry(.045,10,8),new T.MeshBasicMaterial({color:'#fff0b8'}),x,y-.09,z,false);amp.push(m);if(k%3===1)add(new T.ConeGeometry(.06,.08,8),M('#c9623c'),x,y-.03,z,false)}
 for(let k=0;k<wire.length-1;k++){const a=wire[k],b=wire[k+1],d=Math.hypot(b[0]-a[0],b[1]-a[1],b[2]-a[2]);const w=B(d,.012,.012,fer,(a[0]+b[0])/2,(a[1]+b[1])/2,(a[2]+b[2])/2);w.rotation.z=Math.atan2(b[1]-a[1],b[0]-a[0]);w.rotation.y=-Math.atan2(b[2]-a[2],b[0]-a[0])}
 const metal=M('#273040',{metalness:.78,roughness:.26}),chrome=M('#a8b5c4',{metalness:.85,roughness:.2});
 const table=(x,z,rad)=>{const g=new T.Group();g.position.set(x,0,z);s.add(g);
  add(new T.CylinderGeometry(rad,rad,.032,32),metal,0,.72,0,true,g);
  add(new T.TorusGeometry(rad,.014,8,32),chrome,0,.72,0,false,g).rotation.x=Math.PI/2;
  add(new T.CylinderGeometry(.026,.032,.68,12),metal,0,.36,0,true,g);
  add(new T.CylinderGeometry(.17,.2,.025,20),metal,0,.02,0,true,g);
  for(let k=0;k<4;k++){const a=k*Math.PI/2+.4;const f=B(.22,.022,.022,chrome,.09*Math.cos(a),.04,.09*Math.sin(a),g);f.rotation.y=-a;f.rotation.z=.18}
  return g};
 const t1=table(-.9,-.3,.32),t2=table(.05,-1.55,.29);
 const chaise=(x,z,ry)=>{const g=new T.Group();g.position.set(x,0,z);g.rotation.y=ry;s.add(g);
  add(new T.CylinderGeometry(.18,.18,.028,24),M('#3d2e28',{roughness:.65}),0,.37,0,true,g);
  add(new T.TorusGeometry(.18,.012,8,24),chrome,0,.37,0,false,g).rotation.x=Math.PI/2;
  for(const a of[.78,2.36,3.93,5.5]){const leg=add(new T.CylinderGeometry(.011,.014,.37,8),metal,.14*Math.cos(a),.185,.14*Math.sin(a),true,g);leg.rotation.z=-.06*Math.cos(a);leg.rotation.x=.06*Math.sin(a)}
  for(const sx of[-.135,.135]){const post=add(new T.CylinderGeometry(.011,.011,.5,8),metal,sx,.62,-.14,true,g);post.rotation.x=.08}
  const hoop=add(new T.TorusGeometry(.145,.012,8,20,Math.PI),chrome,0,.84,-.165,false,g);hoop.rotation.z=Math.PI;
  for(const y of[.55,.67,.79])B(.27,.016,.012,chrome,0,y,-.16,g);
  return g};
 chaise(-.52,-.16,0);chaise(-1.35,-.72,.88);chaise(.52,-1.55,-1.5);chaise(-.4,-1.55,1.5);
 const vt=tex(128,128,g=>{const q=g.createRadialGradient(64,64,4,64,64,62);q.addColorStop(0,'rgba(255,244,220,.6)');q.addColorStop(1,'rgba(255,244,220,0)');g.fillStyle=q;g.fillRect(0,0,128,128)});
 const tasse=(x,y,z,parent=s)=>{add(new T.CylinderGeometry(.06,.055,.008,20),M('#f3ece0',{roughness:.35}),x,y,z,false,parent);add(new T.CylinderGeometry(.038,.03,.055,20),M('#f8f3e8',{roughness:.3}),x,y+.03,z,true,parent);add(new T.CylinderGeometry(.032,.032,.004,20),M('#4a2c1a',{roughness:.2}),x,y+.058,z,false,parent);const an=add(new T.TorusGeometry(.018,.005,6,12),M('#f8f3e8'),x+.04,y+.03,z,false,parent);an.rotation.y=Math.PI/2};
 tasse(-.78,.74,-.2,t1);tasse(-.08,.74,-1.45,t2);tasse(.18,.74,-1.62,t2);
 B(.12,.008,.16,M('#e8d9bd'),-1.02,.74,-.18,t1);
 add(new T.CylinderGeometry(.045,.05,.07,16),M('#d7cbb3',{roughness:.4}),-1.02,.775,-.18,true,t1);
 const vapeur=[];for(let k=0;k<2;k++){const v=new T.Sprite(new T.SpriteMaterial({map:vt,transparent:true,depthWrite:false}));s.add(v);vapeur.push([v,k/2])}
 const lg=new T.Group();lg.position.set(-.96,.74,-.36);s.add(lg);
 add(new T.CylinderGeometry(.085,.095,.022,12),M('#242a35',{metalness:.8,roughness:.25}),0,.011,0,true,lg);
 for(let k=0;k<4;k++){const a=k*Math.PI/2+.785;add(new T.CylinderGeometry(.007,.007,.19,6),M('#2b3240',{metalness:.8}),.072*Math.cos(a),.115,.072*Math.sin(a),false,lg)}
 add(new T.CylinderGeometry(.072,.078,.18,8),new T.MeshStandardMaterial({color:'#ff9a2e',emissive:'#ff7010',emissiveIntensity:3.2,roughness:.25}),0,.115,0,false,lg);
 add(new T.SphereGeometry(.042,12,10),new T.MeshBasicMaterial({color:'#ff9c22'}),0,.115,0,false,lg);
 add(new T.ConeGeometry(.11,.06,4),M('#242a35',{metalness:.8,roughness:.3}),0,.235,0,true,lg).rotation.y=.785;
 add(new T.TorusGeometry(.05,.006,6,14,Math.PI),M('#c8a45c',{metalness:.8}),0,.275,0,false,lg);
 const halo=new T.Sprite(new T.SpriteMaterial({map:vt,color:'#ff7a18',transparent:true,opacity:.9,depthWrite:false,blending:T.AdditiveBlending}));halo.position.set(0,.12,.06);halo.scale.setScalar(.68);lg.add(halo);
 const llight=pt('#ff9e3c',11,5,-.96,.96,-.36);
 const fac=(seed,c)=>tex(256,512,g=>{g.fillStyle=c;g.fillRect(0,0,256,512);for(let i=0;i<5;i++)for(let j=0;j<11;j++){const v=(i*7+j*13+seed*5)%12;g.fillStyle=v<6?['#ffe3a4','#ffd082','#cbe6ff','#fff0cc','#ffbe9e','#b7d8ff'][v]:'#111632';g.fillRect(14+i*48,16+j*45,34,30)}});
 const V=['#ff4f8b','#38e0ff','#ffd23d','#7dff9a','#ff7a3d','#b18cff'],N=['カラオケ','喫茶','本屋','映画','ゲーム','花屋','時計','ホテル','BAR','ラーメン','古着','写真'],clig=[];
 for(let k=0;k<6;k++){const z=-8.2-k*1.7,x=-3.9+k*1.55,h=5+((k*3)%4),ft=fac(k,['#2a2350','#1c2a55','#33244a'][k%3]);add(new T.BoxGeometry(1.5,h,1.3),new T.MeshStandardMaterial({map:ft,emissive:'#ffffff',emissiveMap:ft,emissiveIntensity:.85}),x,h/2-1,z);
  const n=N[(k*2)%N.length],co=V[k%V.length],t=tex(128,120*n.length+30,(g,w,q)=>{g.fillStyle='#0d0f26';g.fillRect(0,0,w,q);g.strokeStyle=co;g.lineWidth=8;g.strokeRect(7,7,w-14,q-14);g.fillStyle=co;g.shadowColor=co;g.shadowBlur=20;g.font=jp(76);g.textAlign='center';[...n].forEach((l,i)=>g.fillText(l==='ー'?'｜':l,w/2,88+i*104))}),H=.34*n.length+.12;
  clig.push(P(.42,H,t,x-.55,2.3+(k%2)*.5+H/2,z+.72));
  if(k%2===0)P(1.2,.8,tex(256,170,(g,w,q)=>{g.fillStyle=['#ffd9a0','#bfe9ff','#ffc4d8'][k%3];g.fillRect(0,0,w,q);g.fillStyle='rgba(40,20,60,.55)';for(let i=0;i<5;i++)g.fillRect(12+i*46,60+(i*29)%40,26,100)}),x+.2,1.2,z+.7)}
 P(4.2,1.1,tex(640,170,g=>{const q=g.createLinearGradient(0,0,640,170);q.addColorStop(0,'#ff4f8b');q.addColorStop(1,'#5b4bff');g.fillStyle=q;g.fillRect(0,0,640,170);g.fillStyle='#fff';g.font=jp(82);g.textAlign='center';g.fillText('東京の夜',320,112)}),-.8,4.5,-15);
 const marcheurs=[];for(let k=0;k<6;k++){const g=new T.Group();s.add(g);add(new T.CapsuleGeometry(.16,.8,6,12),M(['#2a2f55','#54305e','#2d4a5e','#473b52'][k%4]),0,.72,0,true,g);add(new T.SphereGeometry(.145,14,12),M('#2a1c1c'),0,1.32,0,true,g);if(k%2)add(new T.CylinderGeometry(.02,.02,.55,6),M('#1a1a24'),.12,1.05,.15,false,g);marcheurs.push([g,k])}
 const autos=[];for(let k=0;k<2;k++){const g=new T.Group();s.add(g);B(.7,.22,.34,M('#2a2f40',{metalness:.6,roughness:.35}),0,.16,0,g);add(new T.SphereGeometry(.06,8,8),new T.MeshBasicMaterial({color:'#ff5238'}),-.32,.2,.16,false,g);add(new T.SphereGeometry(.06,8,8),new T.MeshBasicMaterial({color:'#fff0b8'}),.32,.2,-.16,false,g);autos.push([g,k])}
 const neonPre=(x,y,z,txt,co)=>{const t=tex(118,430,(g,w,q)=>{g.fillStyle='#0d0f26';g.fillRect(0,0,w,q);g.strokeStyle=co;g.lineWidth=8;g.strokeRect(7,7,w-14,q-14);g.fillStyle=co;g.shadowColor=co;g.shadowBlur=24;g.font=jp(78);g.textAlign='center';[...txt].forEach((l,i)=>g.fillText(l,w/2,96+i*92))});return P(.36,1.35,t,x,y,z)};
 neonPre(-2.5,2.6,-4.9,'居酒屋','#ff4f8b');neonPre(1.35,2.5,-4.8,'東京','#38e0ff');
 pt('#ff5f9e',9,10,-2.2,2.6,-4.6);pt('#38e0ff',11,11,1.5,2.8,-6.2);pt('#ffc46b',12,8,.6,2.0,-3.1);
 spot('#ffe0b4',34,.3,3.6,-.8,-.5,.75,-1.1,.85,true);
 spot('#ff8fb8',14,-2.6,3.2,-2,-.4,1.0,-.6,.95);
 return {anime(t){
  lg.rotation.z=.025*Math.sin(t*1.6);lg.rotation.x=.018*Math.sin(t*1.1+.7);
  llight.intensity=10+1.2*Math.sin(t*5.3)+.5*Math.sin(t*13.7);
  halo.material.opacity=.75+.15*Math.sin(t*5.3);
  chochin.rotation.z=.06*Math.sin(t*1.2+.4);lanternGrp.rotation.z=.035*Math.sin(t*1.2);
  amp.forEach((a,i)=>a.material.color.setScalar(.72+.28*Math.sin(t*2.4+i*1.3)));
  clig.forEach((e,i)=>e.material.color.setScalar(i%4===1&&Math.sin(t*8+i*2)>.85?.45:1));
  vapeur.forEach(([v,k])=>{const u=(t*.32+k)%1;v.position.set(-.78+.04*Math.sin(t+k*8),.82+u*.55,-.2);v.scale.setScalar(.16+u*.22);v.material.opacity=.55*Math.sin(Math.PI*u)});
  marcheurs.forEach(([g,k])=>{g.position.x=((-4.2+k*1.5+(k%2?1:-1)*t*(.28+.05*(k%3))+14)%10)-5;g.position.z=-6.2-(k%3)*1.1;g.position.y=.02*Math.abs(Math.sin(t*7+k))});
  autos.forEach(([g,k])=>{g.position.x=((-5+k*5+(k?1:-1)*t*1.6+24)%12)-6;g.position.z=-5.5-k*.9});
 }};
};
