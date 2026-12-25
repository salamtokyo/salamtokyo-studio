import {base} from './_base.js';
export default k=>{const {T,s,r,M,add,B,RB,tex}=k,{jp,lum,uni,plan,cyl,bou,panneau,passant,hemi}=base(k);
 s.background=new T.Color('#e9eef0');r.toneMappingExposure=1.12;hemi('#ffffff','#e2e0d6',2.15);const gr=M('#eceff0',{roughness:.45}),inox=M('#c4ccd2',{metalness:.65,roughness:.25}),ve=M('#2f8a5b',{roughness:.85}),vf=M('#256e49');
 const so=tex(256,256,g=>{g.fillStyle='#b9b6ab';g.fillRect(0,0,256,256);for(let i=0;i<900;i++){g.fillStyle=['#98988f','#b5b5ad','#8b8b84'][i%3];g.fillRect((i*37)%256,(i*91)%256,3,3)}});so.wrapS=so.wrapT=T.RepeatWrapping;so.repeat.set(3,12);plan(3.1,16,new T.MeshStandardMaterial({map:so,roughness:.5}),0,0,-6,-Math.PI/2);
 for(const c of[-1,1])plan(.05,16,M('#e3b52f'),c*.72,.004,-6,-Math.PI/2);
 // ville qui défile derrière les vitres
 const vil=tex(2048,256,(g,w,h)=>{const q=g.createLinearGradient(0,0,0,h);q.addColorStop(0,'#7fc0ec');q.addColorStop(1,'#e8f3f4');g.fillStyle=q;g.fillRect(0,0,w,h);for(let i=0;i<60;i++){const x=i*35,a=60+(i*53)%130;g.fillStyle=['#c9ced6','#dcd6cb','#b3bdc9','#e6e2da','#c4b5a8'][i%5];g.fillRect(x,h-a,34,a);g.fillStyle='rgba(70,100,130,.5)';for(let y=h-a+8;y<h-6;y+=15)for(let c=0;c<3;c++)g.fillRect(x+4+c*10,y,6,8);if(i%6===2){g.fillStyle='#f3a9bd';g.beginPath();g.arc(x+20,h-14,24,0,7);g.fill()}}});vil.wrapS=T.RepeatWrapping;vil.anisotropy=16;const vb=vil.clone();vb.needsUpdate=true;
 for(const c of[-1,1]){const x=c*1.56;for(let b=0;b<4;b++){const z=-.6-b*3.6;                      // bancs, portes, vitres
   RB(.5,.14,2.5,.05,ve,c*1.3,.46,z);RB(.1,.52,2.5,.04,vf,c*1.5,.8,z);B(.42,.36,2.4,gr,c*1.34,.18,z);for(const d of[-1.3,1.3]){RB(.5,.9,.05,.02,gr,c*1.3,.78,z+d);cyl(.018,.018,1.95,inox,c*1.06,1.35,z+d)}
   const f=plan(2.3,.95,new T.MeshBasicMaterial({map:c<0?vil:vb,toneMapped:false}),x,1.62,z,0,-c*Math.PI/2);B(.06,.08,2.5,inox,x,1.12,z);B(.06,.08,2.5,inox,x,2.12,z);for(const d of[-1.18,0,1.18])B(.05,1,.05,inox,x,1.62,z+d);
   B(.05,2.35,.98,inox,x,1.18,z-1.8);plan(.62,.85,new T.MeshBasicMaterial({map:c<0?vil:vb,toneMapped:false}),x-c*.03,1.6,z-1.8,0,-c*Math.PI/2);B(.07,2.3,.02,M('#6d767d'),x-c*.01,1.18,z-1.8);
   const pub=[['春の旅','#f3a9bd','桜を見に行こう'],['温泉','#e0793f','週末の小さな旅'],['水族館','#2f7fb5','夜もあいてます'],['本の市','#6b5aa8','古本まつり']][(b+(c>0?2:0))%4];panneau(.95,.34,[[pub[0],62,'#fff'],[pub[2],26,'#fff']],x-c*.12,2.36,z,{fond:pub[1],ry:-c*Math.PI/2,ep:.02})}
  B(.08,.95,16,gr,x+c*.03,.55,-6);B(.08,.6,16,gr,x+c*.03,2.42,-6);cyl(.016,.016,15,inox,c*.95,2.12,-6).rotation.x=Math.PI/2}
 B(3.2,.08,16,new T.MeshStandardMaterial({color:'#f6f7f5',emissive:'#fffdf4',emissiveIntensity:.32}),0,2.74,-6);for(let i=0;i<8;i++)add(new T.BoxGeometry(.42,.03,1.5),uni('#fffdf2'),0,2.69,.6-i*1.9,false);
 // poignées qui se balancent
 const po=[];for(const c of[-1,1])for(let i=0;i<13;i++){const g=new T.Group();g.position.set(c*.95,2.1,.6-i*.85);s.add(g);B(.03,.26,.012,M('#e9e4d6'),0,-.13,0,g);add(new T.TorusGeometry(.075,.014,8,20),M(i%5===0?'#f0a030':'#fbfaf5'),0,-.33,0,true,g);po.push([g,i])}
 // affiches suspendues
 const af=[];[['夏まつり','#d9483b'],['写真展','#2b4a6f'],['新茶の季節','#4f8a4b']].forEach(([a,c],i)=>{const g=new T.Group();g.position.set(0,2.66,-2.4-i*2.4);s.add(g);const l=tex(420,300,x=>{x.fillStyle=c;x.fillRect(0,0,420,300);x.fillStyle='#fff';x.font=jp(76);x.textAlign='center';x.fillText(a,210,150);x.font=jp(30);x.fillText('TOKYO · 東京',210,220);x.fillStyle='#ffd84d';x.beginPath();x.arc(360,60,30,0,7);x.fill()});const m=plan(.62,.44,lum(l,{side:T.DoubleSide}),0,-.24,0,0,0,g);af.push([g,i])});
 // écran au-dessus du couloir, portes du fond
 B(3.2,2.8,.1,gr,0,1.4,-13);RB(.9,2.05,.05,.03,inox,0,1.02,-12.9);plan(.6,.9,uni('#bfe0f0'),0,1.5,-12.86);
 const led=tex(1400,130,g=>{g.fillStyle='#0c1014';g.fillRect(0,0,1400,130);g.font=jp(78);g.fillStyle='#ffb347';g.fillText('次は 渋谷   Next: Shibuya   つぎは しぶや   ',20,92)});led.wrapS=T.RepeatWrapping;led.repeat.x=.45;RB(1.36,.3,.12,.03,M('#22272c'),0,2.5,-1.7);plan(1.26,.2,lum(led),0,2.5,-1.635);
 // voyageurs assis et debout
 passant(-1.24,-1.35,{haut:'#c9a24a',bas:'#3b4252',assis:true},Math.PI/2);passant(1.24,-2.0,{haut:'#5f7fae',cheveux:'#8a8580',jupe:true,assis:true},-Math.PI/2);passant(1.24,-4.6,{haut:'#b0596b',assis:true},-Math.PI/2);passant(-1.24,-5,{haut:'#4a6a58',assis:true},Math.PI/2);const d=passant(.55,-7,{haut:'#2f3644',sac:'#6b4a35'},Math.PI),e=passant(-.5,-8.4,{haut:'#d6d2c6',bas:'#4a5872'},.5);
 return {anime(t){vil.offset.x=t*.055;vb.offset.x=-t*.055;led.offset.x=t*.11;const b=.13*Math.sin(t*2.3)+.05*Math.sin(t*5.1);po.forEach(([g,i])=>g.rotation.z=b*(1+.15*Math.sin(i)));af.forEach(([g,i])=>g.rotation.x=.04*Math.sin(t*2+i));d.rotation.z=b*.12;e.rotation.z=b*.14}}};
