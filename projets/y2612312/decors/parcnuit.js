export default ({T,s,r,M,add,B,RB,tex,spot})=>{
 // Petit parc calme à côté du site du compte à rebours : pelouse, arbres, réverbères, banc ; au loin la baie et le Rainbow Bridge.
 const FEUX=false;
 s.background=new T.Color(FEUX?'#0d1028':'#060a18');s.fog=new T.Fog(FEUX?'#0d1028':'#060a18',12,50);r.toneMappingExposure=1.6;
 s.add(new T.HemisphereLight('#9fb2ee','#2c4a30',1.1));
 add(new T.PlaneGeometry(120,50),new T.MeshBasicMaterial({map:tex(1024,512,g=>{const gr=g.createLinearGradient(0,0,0,512);gr.addColorStop(0,'#050817');gr.addColorStop(1,'#1b2350');g.fillStyle=gr;g.fillRect(0,0,1024,512);for(let i=0;i<220;i++){g.fillStyle=`rgba(255,255,255,${.2+(i%5)*.12})`;g.fillRect((i*197)%1024,(i*71)%330,2,2)}}),fog:false}),0,14,-45,false);
 const mer=add(new T.PlaneGeometry(140,40),new T.MeshStandardMaterial({color:'#0b1430',roughness:.25,metalness:.6}),0,-.06,-38,false);mer.rotation.x=-Math.PI/2;
 for(let i=0;i<18;i++){const h=3+((i*37)%8);add(new T.BoxGeometry(1.6,h,1),new T.MeshStandardMaterial({color:'#121831',emissive:i%2?'#ffd98a':'#9fd3ff',emissiveIntensity:.18}),-26+i*3.1,h/2,-44,false)}
 // pont au loin
 const pont=new T.Group();pont.position.set(-4,0,-34);s.add(pont);const blanc=new T.MeshBasicMaterial({color:'#f4f6ff'});
 for(const x of [-5,5])add(new T.BoxGeometry(.4,8,.4),new T.MeshStandardMaterial({color:'#d9dde8',emissive:'#8aa0ff',emissiveIntensity:.25}),x,4,0,false,pont);
 add(new T.BoxGeometry(26,.3,.8),new T.MeshStandardMaterial({color:'#bcc3d6',emissive:'#ffffff',emissiveIntensity:.15}),0,2.8,0,false,pont);
 for(let k=0;k<=24;k++){const u=k/24,x=-5+10*u,y=8-4.6*Math.sin(Math.PI*u);const b=new T.Mesh(new T.SphereGeometry(.07,6,6),blanc);b.position.set(x,y,0);pont.add(b)}
 // pelouse + allée
 const herbe=add(new T.PlaneGeometry(40,30),new T.MeshStandardMaterial({color:'#3f7a4a',roughness:.95}),0,0,-4,false);herbe.rotation.x=-Math.PI/2;
 const allee=add(new T.PlaneGeometry(2.2,30),new T.MeshStandardMaterial({color:'#4a463f',roughness:.9}),3.4,.005,-4,false);allee.rotation.x=-Math.PI/2;allee.rotation.z=.25;
 // arbres
 const tronc=M('#7a5636'),feu=new T.MeshStandardMaterial({color:'#3d8a52',roughness:.9});
 for(const [x,z,k] of [[-4.2,-2.5,1],[-6.2,-6,1.2],[4.8,-3.2,1.1],[6.6,-8,1.3],[-7.5,-10,1],[8,-11,1.2]]){add(new T.CylinderGeometry(.12*k,.16*k,1.6*k,8),tronc,x,.8*k,z);add(new T.SphereGeometry(1.0*k,14,10),feu,x,2.1*k,z);add(new T.SphereGeometry(.7*k,12,8),feu,x+.5*k,1.8*k,z+.3)}
 // réverbères
 const lamps=[];for(const [x,z] of [[-2.4,-1.4],[3.0,-2.2]]){B(.08,2.8,.08,M('#2a2f3c'),x,1.4,z);const g=add(new T.SphereGeometry(.2,12,10),new T.MeshBasicMaterial({color:'#ffe3a8'}),x,2.9,z,false);const p=new T.PointLight('#ffd99a',14,10,1.4);p.position.set(x,2.8,z);s.add(p);lamps.push(p)}
 // banc
 B(1.6,.08,.45,M('#6b4a2e'),-3.2,.48,-.6);B(1.6,.4,.06,M('#6b4a2e'),-3.2,.75,-.82);for(const dx of [-.7,.7])B(.06,.48,.4,M('#2a2f3c'),-3.2+dx,.24,-.6);
 // feux d'artifice (seulement dans la version « feux »)
 const bouquets=[];const rond=tex(64,64,g=>{const gr=g.createRadialGradient(32,32,0,32,32,30);gr.addColorStop(0,'rgba(255,255,255,1)');gr.addColorStop(.4,'rgba(255,255,255,.8)');gr.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=gr;g.fillRect(0,0,64,64)});
 if(FEUX){const cols=['#ff5a7a','#ffd24a','#7cf2ff','#b38bff','#ffffff','#7dff9a'];
  for(let b=0;b<7;b++){const n=140,pos=new Float32Array(n*3),g=new T.BufferGeometry();g.setAttribute('position',new T.BufferAttribute(pos,3));const m=new T.PointsMaterial({color:cols[b%cols.length],size:.5,transparent:true,depthWrite:false,blending:T.AdditiveBlending});const pts=new T.Points(g,m);s.add(pts);
   const dirs=[];for(let i=0;i<n;i++){const a=Math.random()*Math.PI*2,c=Math.random()*2-1,sq=Math.sqrt(1-c*c);dirs.push([Math.cos(a)*sq,c,Math.sin(a)*sq*.4])}
   const lum={position:new T.Vector3(),intensity:0};
   bouquets.push({pts,g,m,dirs,lum,cx:-5+((b*3.3)%10),cy:4.6+((b*1.7)%3.2),cz:-16-((b*3)%6),per:2.2+(b%3)*.5,off:b*.55})}}
 return {anime(t){
  lamps.forEach((p,i)=>p.intensity=13+Math.sin(t*3+i)*.6);
  bouquets.forEach(o=>{const u=((t+o.off)%o.per)/o.per;const R=u*3.6,fall=u*u*1.6;const a=o.g.attributes.position.array;o.dirs.forEach((d,i)=>{a[i*3]=o.cx+d[0]*R;a[i*3+1]=o.cy+d[1]*R-fall;a[i*3+2]=o.cz+d[2]*R});o.g.attributes.position.needsUpdate=true;o.m.opacity=u<.08?u/.08:Math.max(0,1-(u-.08)/.75);o.lum.position.set(o.cx,o.cy,o.cz);o.lum.intensity=u<.3?60*(1-u/.3):0});
 }};
};