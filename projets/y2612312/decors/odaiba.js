export default ({T,s,r,M,add,B,RB,tex,spot})=>{
 // Odaiba, le 31 décembre vers minuit : promenade au bord de la baie, Rainbow Bridge illuminé, gratte-ciel en face,
 // foule en silhouettes derrière la rambarde, banderole COUNTDOWN 2027, panneau horloge 23:50, drones qui dessinent 2027.
 s.background=new T.Color('#070b1c');s.fog=new T.Fog('#070b1c',14,60);r.toneMappingExposure=1.55;
 s.add(new T.HemisphereLight('#8a9ee0','#2a2c3a',1.0));
 const jp=z=>`900 ${z}px "Noto Sans CJK JP",sans-serif`;
 // ciel étoilé (grand plan au fond)
 add(new T.PlaneGeometry(120,50),new T.MeshBasicMaterial({map:tex(1024,512,g=>{const gr=g.createLinearGradient(0,0,0,512);gr.addColorStop(0,'#050817');gr.addColorStop(1,'#1b2350');g.fillStyle=gr;g.fillRect(0,0,1024,512);for(let i=0;i<260;i++){g.fillStyle=`rgba(255,255,255,${.25+(i%5)*.12})`;g.fillRect((i*197)%1024,(i*71)%330,2,2)}}),fog:false}),0,14,-45,false);
 // mer
 const mer=add(new T.PlaneGeometry(140,60),new T.MeshStandardMaterial({color:'#0b1430',roughness:.25,metalness:.6}),0,-.05,-34,false);mer.rotation.x=-Math.PI/2;
 const reflets=[];for(let i=0;i<46;i++){const c=['#ffd27a','#9fd3ff','#ff9fb7','#ffffff'][i%4];const m=add(new T.PlaneGeometry(.06+(i%3)*.04,1.6),new T.MeshBasicMaterial({color:c,transparent:true,opacity:.35}),-22+(i*0.97)%44,.01,-18-(i*1.7)%10,false);m.rotation.x=-Math.PI/2;reflets.push(m)}
 // gratte-ciel en face (fenêtres allumées)
 const fen=(w,h,c)=>tex(128,256,g=>{g.fillStyle='#10152a';g.fillRect(0,0,128,256);for(let y=8;y<256;y+=12)for(let x=6;x<128;x+=14){if(((x*7+y*3)%11)<6){g.fillStyle=c;g.fillRect(x,y,8,6)}}});
 for(let i=0;i<22;i++){const h=3+((i*37)%9);const w=1.4+(i%3)*.6;add(new T.BoxGeometry(w,h,1.2),new T.MeshStandardMaterial({map:fen(w,h,i%2?'#ffd98a':'#bfe3ff'),emissive:'#ffffff',emissiveMap:fen(w,h,i%2?'#ffd98a':'#bfe3ff'),emissiveIntensity:.55}),-30+i*2.9,h/2,-42,false)}
 // Rainbow Bridge : deux pylônes, câbles en chaînette, tablier, lumières blanches
 const pont=new T.Group();pont.position.set(2,0,-24);s.add(pont);
 const blanc=new T.MeshBasicMaterial({color:'#f4f6ff'});
 for(const x of [-6,6]){add(new T.BoxGeometry(.5,9,.5),new T.MeshStandardMaterial({color:'#d9dde8',emissive:'#8aa0ff',emissiveIntensity:.25}),x,4.5,0,false,pont);add(new T.BoxGeometry(1.6,.3,.5),blanc,x,6.5,0,false,pont)}
 add(new T.BoxGeometry(30,.35,1),new T.MeshStandardMaterial({color:'#bcc3d6',emissive:'#ffffff',emissiveIntensity:.15}),0,3.2,0,false,pont);['#ff5a5a','#ffb35a','#ffe35a','#6aff8a','#5ab8ff','#b35aff'].forEach((c,i)=>add(new T.BoxGeometry(30,.07,1.05),new T.MeshBasicMaterial({color:c}),0,3.0-i*.07,0,false,pont));
 const cable=(x0,x1,y0,yb)=>{const pts=[];for(let k=0;k<=30;k++){const u=k/30,x=x0+(x1-x0)*u,y=y0-(y0-yb)*Math.sin(Math.PI*u)*1.0;pts.push(new T.Vector3(x,y,0))}const g=new T.BufferGeometry().setFromPoints(pts);const l=new T.Line(g,new T.LineBasicMaterial({color:'#ffffff'}));pont.add(l);pts.forEach((p,k)=>{if(k%2==0){const b=new T.Mesh(new T.SphereGeometry(.07,6,6),blanc);b.position.copy(p);pont.add(b)}})};
 cable(-6,6,9,3.6);cable(-15,-6,4,9);cable(6,15,9,4);
 // promenade (sol), rambarde au bord de l'eau
 const sol=add(new T.PlaneGeometry(40,14),new T.MeshStandardMaterial({color:'#3a3d48',roughness:.8}),0,0,2,false);sol.rotation.x=-Math.PI/2;
 for(let x=-14;x<=14;x+=.9)B(.05,1.0,.05,M('#c9ced8',{metalness:.6,roughness:.3}),x,.5,-5.2);
 B(28,.06,.08,M('#d9dde8',{metalness:.6,roughness:.3}),0,1.0,-5.2);
 // foule en silhouettes contre la rambarde, avec des bâtons lumineux
 const tete=new T.MeshStandardMaterial({color:'#141826',roughness:.9});const corps=new T.MeshStandardMaterial({color:'#1c2132',roughness:.9});
 const sticks=[];
 for(let i=0;i<34;i++){const x=-12+(i*0.73)%24+((i*13)%7)*.05,z=-4.3+((i*29)%7)*.18,h=1.45+((i*17)%5)*.07;add(new T.CapsuleGeometry(.2,h-.55,4,8),corps,x,(h-.2)/2,z,false);add(new T.SphereGeometry(.15,10,8),tete,x,h-.05,z,false);if(i%3==0){const st=add(new T.CylinderGeometry(.03,.03,.45,6),new T.MeshBasicMaterial({color:['#ff6ad5','#7cf2ff','#ffe36a'][i%3]}),x+.18,h+.15,z,false);sticks.push({st,i,h})}}
 // banderole COUNTDOWN 2027 sur deux mâts
 for(const x of [-7.6,-3.4])B(.1,4.2,.1,M('#2a2f3c'),x,2.1,-4.6);
 add(new T.PlaneGeometry(4.2,.6),new T.MeshBasicMaterial({map:tex(740,100,g=>{g.fillStyle='#16203f';g.fillRect(0,0,740,100);g.strokeStyle='#ffd27a';g.lineWidth=6;g.strokeRect(4,4,732,92);g.fillStyle='#ffffff';g.font='800 54px Fredoka, sans-serif';g.textAlign='center';g.fillText('COUNTDOWN 2027  ·  カウントダウン',370,70)})}),-5.5,3.9,-4.55,false);
 // panneau horloge 23:50
 const hc=document.createElement('canvas');hc.width=256;hc.height=96;const hg=hc.getContext('2d');const ht=new T.CanvasTexture(hc);ht.colorSpace=T.SRGBColorSpace;
 const ecr=add(new T.PlaneGeometry(1.6,.6),new T.MeshBasicMaterial({map:ht}),5.2,2.3,-3.0,false);B(.08,2.0,.08,M('#2a2f3c'),5.2,1.0,-3.05);
 // drones : grille de points qui dessine 2027 dans le ciel
 const motif=['01110 01110 01110 11111','10001 10011 10001 00001','00010 10101 00010 00010','00100 11001 00100 00100','11111 01110 11111 00100'];
 const drones=[];const dm=new T.MeshBasicMaterial({color:'#9fe6ff'});
 for(let row=0;row<5;row++){const L=motif[row];for(let c=0;c<L.length;c++){if(L[c]==' ')continue;const d=new T.Mesh(new T.SphereGeometry(.11,8,8),dm.clone());const cx=-3+c*.55,cy=7.6-row*.55;d.userData={cx,cy,on:L[c]=='1',k:row*30+c};d.position.set(cx,cy,-16);s.add(d);drones.push(d)}}
 spot('#ffe0b0',18,0,6,6,0,1.2,0,.7,true);
 const lune=new T.DirectionalLight('#9fb4e6',.45);lune.position.set(-6,8,6);s.add(lune);
 let last=-1;
 return {anime(t){
  reflets.forEach((m,i)=>{m.material.opacity=.22+.18*Math.sin(t*2+i)});
  sticks.forEach(o=>{o.st.rotation.z=Math.sin(t*5+o.i)*.5;o.st.position.y=o.h+.15+Math.abs(Math.sin(t*5+o.i))*.08});
  drones.forEach(d=>{const u=d.userData;const show=u.on?1:.0;d.position.y=u.cy+Math.sin(t*1.3+u.k)*.08;d.material.color.set(u.on?'#9fe6ff':'#3a4a6a');d.scale.setScalar(u.on?1:.6)});
  const sec=Math.floor(t);if(sec!==last){last=sec;const mm=50+Math.min(9,Math.floor(t/6));hg.fillStyle='#0b0f1e';hg.fillRect(0,0,256,96);hg.fillStyle='#ff5a5a';hg.font='700 64px "DejaVu Sans Mono",monospace';hg.textAlign='center';hg.fillText(`23:${mm}`,128,72);ht.needsUpdate=true}
 }};
};
