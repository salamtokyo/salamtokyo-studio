import {base} from './_base.js';
export default k=>{const {T,s,r,M,add,B,RB,tex}=k,{jp,lum,uni,ciel,plan,sol,cyl,bou,panneau,passant,plante,soleil,hemi}=base(k);
 ciel(['#5fa9e6','#a9d5f2','#e9f4f8','#f7f3ea']);r.toneMappingExposure=1.08;hemi('#ffffff','#c9ccd2',1.5);soleil('#fff1d8',2.2,-5,9,4,10);
 sol(new T.MeshStandardMaterial({map:(()=>{const t=tex(512,512,g=>{g.fillStyle='#dcdfe3';g.fillRect(0,0,512,512);for(let i=0;i<4;i++)for(let j=0;j<4;j++){g.fillStyle=(i+j)%2?'#d5d9de':'#e2e5e8';g.fillRect(i*128+2,j*128+2,124,124)}});t.wrapS=t.wrapT=T.RepeatWrapping;t.repeat.set(9,11);return t})(),roughness:.18,metalness:.12}));
 // baie vitrée, piste et avions sans marque
 plan(60,30,M('#aab4b4'),0,-.6,-34,-Math.PI/2);plan(60,6,M('#a9c78f'),0,-.55,-30,-Math.PI/2);
 const av=[];const avion=(x,y,z,e,c)=>{const g=new T.Group();g.position.set(x,y,z);g.scale.setScalar(e);s.add(g);const b=M('#f6f8fa',{roughness:.35}),q=M(c);const f=add(new T.CapsuleGeometry(.55,5.4,10,24),b,0,0,0,true,g);f.rotation.z=Math.PI/2;const d=add(new T.BoxGeometry(.95,1.5,.12),q,2.95,.85,0,true,g);d.rotation.z=-.3;add(new T.BoxGeometry(.9,.07,2.6),b,2.9,.25,0,true,g);const a=add(new T.BoxGeometry(1.5,.1,7),b,.2,-.22,0,true,g);a.position.z=0;for(const c of[-1,1])cyl(.26,.24,.9,M('#c9d1d8'),-.2,-.5,c*1.7,g).rotation.z=Math.PI/2;for(let i=0;i<15;i++)add(new T.BoxGeometry(.13,.16,.02),uni('#38536b'),-2.4+i*.33,.14,.55,false,g);add(new T.BoxGeometry(.3,.16,.7),uni('#22384a'),-3,.2,0,false,g);return g};
 avion(-1.2,.75,-17,.95,'#2f9c8f');av.push(avion(6,6.4,-30,.8,'#e58a3c'));
 const mt=M('#f2f4f6',{metalness:.3,roughness:.4});for(let i=-5;i<=5;i++)B(.12,7,.2,mt,i*1.75,3.5,-11);for(const y of[2.3,4.6])B(20,.1,.18,mt,0,y,-11);const v=plan(20,7,new T.MeshStandardMaterial({color:'#cfe8f5',transparent:true,opacity:.14,roughness:.05}),0,3.5,-11.05);
 // toit à poutres
 for(let i=0;i<6;i++){const a=add(new T.TorusGeometry(9,.13,8,40,Math.PI*.5),mt,0,-3.2,-1.5-i*2,true);a.rotation.z=Math.PI*.25}
 // panneaux suspendus
 for(const[x,z,l,f]of[[-.95,-3.6,[['到着  ↓',74,'#1c1c1c'],['Arrivals',52,'#1c1c1c']],'#f7c931'],[1.15,-4.6,[['電車・バス →',58,'#fff'],['Trains · Buses',42,'#dfe6ee']],'#1f4e79']]){panneau(1.75,.62,l,x,3.25,z,{fond:f});for(const c of[-.7,.7])cyl(.012,.012,2,M('#9aa3ab'),x+c,4.55,z)}
 // tableau des vols
 const V=[['10:25','ソウル','SEOUL','A12'],['10:40','ジャカルタ','JAKARTA','B07'],['11:05','ドバイ','DUBAI','C03'],['11:20','パリ','PARIS','A09'],['11:45','クアラルンプール','KUALA LUMPUR','B14'],['12:10','札幌','SAPPORO','D02']];
 const tb=tex(900,560,g=>{g.fillStyle='#10151c';g.fillRect(0,0,900,560);g.fillStyle='#f7c931';g.font=jp(44);g.fillText('✈ 出発  Departures',28,60);V.forEach((l,i)=>{const y=128+i*74;g.fillStyle=i%2?'#161d27':'#1c2531';g.fillRect(14,y-46,872,66);g.font=jp(34);g.fillStyle='#ffd866';g.fillText(l[0],30,y);g.fillStyle='#fff';g.fillText(l[2],180,y);g.fillStyle='#9fb4c8';g.font=jp(24);g.fillText(l[1],510,y);g.fillStyle='#7ee0a1';g.font=jp(34);g.fillText(l[3],790,y)})});
 B(2.36,1.5,.12,M('#23282f'),-1.5,1.98,-7.4);plan(2.25,1.4,lum(tb),-1.5,1.98,-7.33);for(const c of[-2.5,-.5])cyl(.05,.05,1.4,mt,c,.6,-7.4);
 // tapis à bagages qui tourne
 const inox=M('#b9c1c8',{metalness:.6,roughness:.3}),ca=M('#2c3036');RB(2.3,.34,1.5,.14,inox,-2.35,.2,-3.4);RB(2.2,.05,1.36,.02,ca,-2.35,.4,-3.4);const bag=[];['#c8553d','#2f7d8c','#e2b13c','#5b4b8a','#3c7a4e','#d98ba3'].forEach((c,i)=>{const g=new T.Group();s.add(g);RB(.42,.5,.24,.06,M(c),0,.25,0,g);for(const x of[-.1,.1])B(.02,.46,.25,M('#0002'.slice(0,4)),x,.25,0,g);B(.16,.04,.05,M('#333'),0,.53,0,g);bag.push(g)});
 // comptoir information
 RB(1.9,.98,.62,.06,M('#f4f5f6'),1.75,.49,-1.5);RB(2,.06,.74,.02,M('#c48a52'),1.75,1,-1.5);panneau(1.3,.34,[['案内  Information',52,'#fff']],1.72,.62,-1.17,{fond:'#1f4e79',ep:0});RB(.36,.26,.03,.02,M('#2a2e34'),2.25,1.2,-1.5);
 const q=add(new T.TorusGeometry(.2,.03,10,30),uni('#f7c931'),1.72,2.55,-1.9,false);panneau(.24,.3,[['i',74,'#1f4e79']],1.72,2.55,-1.9,{fond:'#f7c931',ep:.03});
 // sièges et plantes
 for(let i=0;i<3;i++){const x=.05+i*.5;RB(.44,.07,.42,.03,M('#3f5f86'),x,.44,-5.6);RB(.44,.46,.06,.03,M('#3f5f86'),x,.7,-5.82)}B(1.6,.05,.08,inox,.55,.38,-5.6);plante(2.7,-4.9,1.5);plante(-3.2,-6,1.6);
 // valises des voyageurs
 for(const[x,z,c,h]of[[-1.02,-.55,'#e8a0b4',.62],[.92,-.62,'#3f7d5e',.54]]){RB(.38,h,.24,.06,M(c),x,h/2+.07,z);B(.02,.34,.02,inox,x-.1,h+.22,z-.08);B(.02,.34,.02,inox,x+.1,h+.22,z-.08);B(.24,.03,.03,M('#2a2a2a'),x,h+.4,z-.08);for(const a of[-.13,.13])bou(.04,M('#222'),x+a,.04,z)}
 const P=[[passant(-3,-6.4,{haut:'#d8a24a',valise:'#4a5a78'},Math.PI/2),.55,0],[passant(3,-8,{haut:'#6b4f7d',jupe:true,bas:'#3b3547',valise:'#b8483a'},-Math.PI/2),-.5,3],[passant(0,-9.2,{haut:'#4d7a6a',sac:'#c9803a'},Math.PI/2),.42,5]];
 return {anime(t){bag.forEach((b,i)=>{const a=(t*.12+i/6)*Math.PI*2;b.position.set(-2.35+Math.cos(a)*.82,.42,-3.4+Math.sin(a)*.42);b.rotation.y=-a});P.forEach(([g,v,d])=>{g.position.x=((d+t*v+4+800)%8)-4;g.userData.marche(t,Math.abs(v)*2)});av[0].position.x=6-t*.5;av[0].position.y=5.6+t*.14}}};
