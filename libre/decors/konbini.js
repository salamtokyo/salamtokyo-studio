export default ({T,s,r,M,add,B,RB,tex,spot})=>{
 s.background=new T.Color('#101a33');r.toneMappingExposure=1.12;s.add(new T.HemisphereLight('#ffffff','#cfc8bb',1.7));
 const jp='900 %px "Noto Sans CJK JP",sans-serif',ec=(t,f,c,w=512,h=128,z=80)=>tex(w,h,g=>{g.fillStyle=f;g.fillRect(0,0,w,h);g.fillStyle=c;g.font=jp.replace('%',z);g.textAlign='center';g.textBaseline='middle';g.fillText(t,w/2,h/2)});
 const pan=(w,h,t,x,y,z,ry=0,lum=false)=>{const m=add(new T.PlaneGeometry(w,h),lum?new T.MeshBasicMaterial({map:t}):new T.MeshStandardMaterial({map:t,roughness:.6}),x,y,z,false);m.rotation.y=ry;return m};
 const sol=tex(512,512,g=>{g.fillStyle='#e9e6de';g.fillRect(0,0,512,512);g.strokeStyle='#cfcabd';g.lineWidth=4;for(let i=0;i<=512;i+=128){g.strokeRect(i,0,128,512);g.strokeRect(0,i,512,128)}});sol.wrapS=sol.wrapT=T.RepeatWrapping;sol.repeat.set(5,6);
 const f=add(new T.PlaneGeometry(12,14),new T.MeshStandardMaterial({map:sol,roughness:.35}),0,0,-1,false);f.rotation.x=-Math.PI/2;
 B(12,3.4,.1,M('#f5f2ea'),0,1.7,-5.6);B(.1,3.4,14,M('#efeadd'),3.4,1.7,-1);B(.1,3.4,14,M('#efeadd'),-3.6,1.7,-1);B(12,.08,14,M('#fbfaf5'),0,3.4,-1);
 for(const z of[-4.4,-2.6,-.8])for(const x of[-2,0,2]){add(new T.BoxGeometry(1.5,.03,.22),new T.MeshBasicMaterial({color:'#ffffff'}),x,3.34,z,false)}
 // bandeau et frigos du fond
 pan(7,.5,ec('いらっしゃいませ　お弁当　おにぎり　飲みもの','#2F7D6B','#fff',2048,146,92),0,2.95,-5.52);
 const c=['#e8574a','#f2c14e','#6baa62','#3e7cb8','#e8913a','#9a5fb0','#f4f1ea','#d9486e'];
 for(let k=0;k<5;k++){const x=-2.9+k*1.05;RB(.98,2.35,.5,.03,M('#dfe5e8'),x,1.3,-5.3);add(new T.PlaneGeometry(.86,2.1),new T.MeshBasicMaterial({color:'#dff3ff'}),x,1.32,-5.03,false);
  for(let e=0;e<5;e++){B(.86,.02,.18,M('#aab6bc'),x,.38+e*.42,-4.98);for(let j=0;j<7;j++){const b=add(new T.CylinderGeometry(.045,.05,.27,10),M(c[(j*3+e+k)%8],{roughness:.3}),x-.36+j*.12,.53+e*.42,-4.95);if(j%3===0)add(new T.CylinderGeometry(.022,.022,.05,8),M('#fff'),x-.36+j*.12,.69+e*.42,-4.95)}}}
 // gondole de gauche et présentoir à onigiri
 const gon=(x,z,w,ry)=>{const g=new T.Group();g.position.set(x,0,z);g.rotation.y=ry;s.add(g);B(w,1.55,.08,M('#f1efe8'),0,.78,-.22,g);for(let e=0;e<4;e++){B(w,.03,.42,M('#d8d4c8'),0,.18+e*.38,0,g);B(w,.05,.02,M(e%2?'#e8574a':'#f2c14e'),0,.15+e*.38,.215,g);for(let j=0;j<w/.17-1;j++)RB(.13,.2+.06*((j*7+e)%3)/2,.1,.015,M(c[(j*5+e*3)%8]),-w/2+.12+j*.17,.32+e*.38,.08,g)}};
 gon(-2.45,-2.2,2.6,Math.PI/2);gon(-1.3,-3.7,1.7,0);
 const on=(x,y,z)=>{const q=new T.Shape();q.moveTo(-.085,-.07);q.lineTo(.085,-.07);q.quadraticCurveTo(.11,-.07,.1,-.04);q.lineTo(.02,.09);q.quadraticCurveTo(0,.11,-.02,.09);q.lineTo(-.1,-.04);q.quadraticCurveTo(-.11,-.07,-.085,-.07);add(new T.ExtrudeGeometry(q,{depth:.05,bevelSize:.012,bevelThickness:.012}),M('#fdfcf6'),x,y,z);B(.09,.075,.085,M('#1d2a22'),x,y-.045,z+.025)};
 B(1.5,.9,.5,M('#e6dfd0'),.2,.45,-3.55);for(let e=0;e<3;e++){B(1.5,.03,.36,M('#cfc6b2'),.2,.98+e*.34,-3.6);for(let j=0;j<6;j++)on(-.42+j*.25,1.1+e*.34,-3.52)}B(1.56,.05,.4,M('#2F7D6B'),.2,1.98,-3.6);pan(1.4,.26,ec('おにぎり','#fff8e4','#c8372d',512,96,76),.2,2.16,-3.45);
 // caisse
 RB(2.3,.9,.62,.03,M('#f6f3ec'),1.55,.46,-1.52);B(2.36,.06,.7,M('#8b6a4a'),1.55,.95,-1.52);B(2.3,.16,.01,M('#2F7D6B'),1.55,.72,-1.2);B(2.3,.05,.012,M('#f2c14e'),1.55,.6,-1.2);pan(.6,.2,ec('レジ','#2F7D6B','#fff',300,100,72),.86,.36,-1.19);
 RB(.36,.26,.05,.02,M('#23272f'),1.62,1.2,-1.62);B(.06,.16,.06,M('#555'),1.62,1.03,-1.64);
 RB(.5,.44,.34,.02,M('#ddeaf0',{transparent:true,opacity:.45}),2.05,1.2,-1.5);for(let j=0;j<6;j++)add(new T.SphereGeometry(.05,12,10),M('#c47f33'),1.9+(j%3)*.13,1.06+.16*(j>2),-1.45);
 RB(1.9,1.5,.12,.03,M('#e9e4d8'),1.75,1.75,-3.3);for(let e=0;e<3;e++)for(let j=0;j<11;j++)B(.12,.24,.06,M(c[(j+e*3)%8]),1.02+j*.15,1.3+e*.42,-3.2);
 for(const[x,t,k]of[[-1.7,'新発売','#d9486e'],[1.2,'あたたかい','#e8913a']]){const p=pan(.95,.34,ec(t,k,'#fff',384,136,82),x,2.62,-2.3);const y=p.position.y;p.userData=y}
 const dr=[];for(let k=0;k<6;k++){const d=pan(.3,.42,ec(['肉まん','お茶','麺','甘','冷','旬'][k],c[k],'#fff',150,210,k===0?46:80),-2.2+k*.85,2.72,-4.2);dr.push(d)}
 spot('#fff4dc',40,1.2,3.2,1.8,.4,.8,-1,.8,true);
 return {anime(t){dr.forEach((d,i)=>d.rotation.z=.05*Math.sin(t*1.3+i))}};
};
