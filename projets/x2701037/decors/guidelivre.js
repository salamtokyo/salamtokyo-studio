export default ({T,s,r,M,add,B,RB,tex,spot})=>{
 s.background=new T.Color('#f7efe2');r.toneMappingExposure=1.15;s.add(new T.HemisphereLight('#fff8ee','#d8c8a8',1.7));
 const jp=z=>`900 ${z}px "Noto Sans CJK JP",sans-serif`;
 const en=(z,w=800)=>`${w} ${z}px Nunito, sans-serif`;

 // warm tabletop surface
 const wood=tex(1024,1024,(g,w,h)=>{
  g.fillStyle='#e8d3b3'; g.fillRect(0,0,w,h);
  for(let i=0;i<120;i++){g.strokeStyle=`rgba(150,100,55,${0.04+(i%5)*0.01})`;g.lineWidth=1+(i%3);g.beginPath();
   const y=i*9+Math.sin(i)*6; g.moveTo(0,y); for(let x=0;x<=w;x+=40){g.lineTo(x,y+Math.sin(x*0.02+i)*8);} g.stroke();}
  for(let i=0;i<1200;i++){g.fillStyle=`rgba(120,70,30,${Math.random()*0.05})`;g.fillRect(Math.random()*w,Math.random()*h,2,2);}
 });
 wood.wrapS=wood.wrapT=T.RepeatWrapping; wood.repeat.set(2,2);
 const table=add(new T.PlaneGeometry(8,6),new T.MeshStandardMaterial({map:wood,roughness:.75,color:'#f0dcc0'}),0,0.72,-1.5,false);
 table.rotation.x=-Math.PI/2;

 // soft backdrop wall
 B(8,4,.1,M('#efe3d3'),0,2.1,-4.2);
 B(8,.1,6,M('#f4eadb'),0,3.6,-1.2);
 // side warm panels for depth
 B(.1,4,6,M('#eadbc7'),-3.2,1.8,-1.2);
 B(.1,4,6,M('#eadbc7'),3.2,1.8,-1.2);

 // decorative hanging lantern/card at back
 const poster=add(new T.PlaneGeometry(1.2,1.6),new T.MeshStandardMaterial({map:tex(512,700,(g,w,h)=>{
  g.fillStyle='#fffaf2'; g.fillRect(0,0,w,h);
  g.strokeStyle='#2F6B4F'; g.lineWidth=18; g.strokeRect(20,20,w-40,h-40);
  g.fillStyle='#2F6B4F'; g.fillRect(0,0,w,120);
  g.fillStyle='#fff'; g.font='900 54px Nunito, sans-serif'; g.textAlign='center'; g.fillText('HALAL TIPS',w/2,75);
  g.fillStyle='#E8574A'; g.font=jp(120); g.fillText('豚',w/2,300);
  g.fillStyle='#333'; g.font=en(46,800); g.fillText('= pork',w/2,390);
  g.fillStyle='#2F6B4F'; g.font=jp(100); g.fillText('酒',w/2,520);
  g.fillStyle='#333'; g.font=en(42,800); g.fillText('= alcohol',w/2,600);
  g.fillStyle='#F2C94C'; g.fillRect(60,640,w-120,18);
 }) ,roughness:.8}),-2.1,2.0,-4.1,false);

 // little plant for depth
 add(new T.CylinderGeometry(.16,.14,.28,20),M('#eadfce'),2.2,.86,-2.2);
 for(let i=0;i<12;i++){const lf=add(new T.SphereGeometry(.2,14,10),M(i%2?'#5a9a60':'#3f7f52'),2.2+Math.cos(i*2.1)*.18,1.3+i*0.05,-2.2+Math.sin(i*2.1)*.14); lf.scale.set(.45,1,.18); lf.rotation.set(Math.sin(i)*.5,i,Math.cos(i)*-.7);}

 // OPEN BOOK "Salam Tokyo"
 const book = new T.Group(); book.position.set(0,0.76,-1.35); s.add(book);
 // cover base
 RB(2.2,0.06,1.5,0.03,M('#2F6B4F'),0,0,0,book);
 // spine
 B(0.08,0.09,1.52,M('#1F4F39'),0,0.03,0,book);

 // left page block
 const pageMat = M('#FFFDF7');
 const leftPage = RB(1.0,0.05,1.38,0.02,pageMat,-0.53,0.055,0,book);
 const rightPage = RB(1.0,0.05,1.38,0.02,pageMat,0.53,0.055,0,book);
 leftPage.rotation.z = 0.04; rightPage.rotation.z = -0.04; leftPage.position.y=0.06; rightPage.position.y=0.06;

 // page content texture left
 const leftTex=tex(1024,1400,(g,w,h)=>{
  g.fillStyle='#FFFDF8'; g.fillRect(0,0,w,h);
  // margin
  g.strokeStyle='#F0E6D6'; g.lineWidth=2; g.strokeRect(40,40,w-80,h-80);
  // title small
  g.fillStyle='#2F6B4F'; g.font='800 44px Nunito, sans-serif'; g.textAlign='center'; g.fillText('Salam Tokyo Guide',w/2,100);
  g.fillStyle='#E8A0B4'; g.fillRect(180,125, w-360,6);
  // food illustrations (simple cute)
  // onigiri
  g.save(); g.translate(250,320);
  g.fillStyle='#1f2a22'; g.beginPath(); g.roundRect(-70,40,140,90,18); g.fill();
  g.fillStyle='#F7F2E8'; g.beginPath(); g.moveTo(0,-90); g.quadraticCurveTo(70,-60,95,40); g.lineTo(-95,40); g.quadraticCurveTo(-70,-60,0,-90); g.fill();
  g.strokeStyle='#DDD2BE'; g.lineWidth=4; g.stroke();
  g.restore();
  g.fillStyle='#333'; g.font=en(44,800); g.textAlign='center'; g.fillText('Onigiri check',250,470);

  // ramen bowl
  g.save(); g.translate(760,330);
  g.fillStyle='#D8573A'; g.beginPath(); g.ellipse(0,40,120,55,0,0,Math.PI); g.fill();
  g.fillStyle='#F2D9A6'; g.beginPath(); g.ellipse(0,10,115,45,0,0,Math.PI*2); g.fill();
  g.strokeStyle='#E8B85A'; g.lineWidth=8; for(let i=-70;i<=70;i+=28){g.beginPath(); g.moveTo(i,-10); g.quadraticCurveTo(i+10,20,i,45); g.stroke();}
  g.fillStyle='#F5EBDD'; g.beginPath(); g.arc(-35,-10,22,0,Math.PI*2); g.fill();
  g.fillStyle='#F4B36A'; g.beginPath(); g.arc(45,-5,20,0,Math.PI*2); g.fill();
  g.restore();
  g.fillStyle='#333'; g.font=en(44,800); g.fillText('Ask ingredients',760,470);

  // cute mascot fish card
  g.save(); g.translate(250,760);
  g.fillStyle='#DFF6FB'; g.strokeStyle='#8FD0E4'; g.lineWidth=5; g.beginPath(); g.roundRect(-150,-150,300,260,24); g.fill(); g.stroke();
  g.fillStyle='#FFB36B'; g.beginPath(); g.ellipse(0,10,95,65,0,0,Math.PI*2); g.fill();
  g.fillStyle='#fff'; g.beginPath(); g.arc(45,-10,18,0,Math.PI*2); g.fill();
  g.fillStyle='#333'; g.beginPath(); g.arc(52,-8,8,0,Math.PI*2); g.fill();
  g.strokeStyle='#B4553A'; g.lineWidth=4; g.beginPath(); g.arc(78,10,14,.1,Math.PI-.1); g.stroke();
  g.fillStyle='#1F6F93'; g.font='900 42px Fredoka, Nunito, sans-serif'; g.textAlign='center'; g.fillText('SEA FRIEND ?',0,190);
  g.restore();

  // warning note
  g.save(); g.translate(760,760);
  g.fillStyle='#FFF3F2'; g.strokeStyle='#E57373'; g.lineWidth=5; g.beginPath(); g.roundRect(-160,-150,320,260,24); g.fill(); g.stroke();
  g.fillStyle='#C62828'; g.font=jp(120); g.textAlign='center'; g.fillText('豚',0,20);
  g.fillStyle='#C62828'; g.font=en(48,900); g.fillText('PORK',0,95);
  g.fillStyle='#555'; g.font=en(34,700); g.fillText('check the back!',0,175);
  g.restore();

  // footer
  g.fillStyle='#888'; g.font=en(30,700); g.fillText('Read labels, eat happy.',w/2,h-70);
 });

 const rightTex=tex(1024,1400,(g,w,h)=>{
  g.fillStyle='#FFFDF8'; g.fillRect(0,0,w,h);
  g.strokeStyle='#F0E6D6'; g.lineWidth=2; g.strokeRect(40,40,w-80,h-80);
  g.fillStyle='#C44536'; g.font='900 52px Nunito, sans-serif'; g.textAlign='center'; g.fillText('KANJI CHECK',w/2,105);
  g.fillStyle='#F2C94C'; g.fillRect(260,130, w-520,8);

  const rows=[
    ['豚','buta','pork','#FDE8E8','#C62828'],
    ['肉','niku','meat','#FFF4DB','#B06A00'],
    ['酒','sake','alcohol','#EAF2FF','#2B5CAB'],
    ['魚','sakana','fish','#EAF9F1','#1F7A57']
  ];
  rows.forEach((r0,i)=>{
    const y=220+i*250;
    g.fillStyle=r0[3]; g.strokeStyle='#E5DDD0'; g.lineWidth=3;
    g.beginPath(); g.roundRect(90,y-40,w-180,190,24); g.fill(); g.stroke();
    g.fillStyle=r0[4]; g.font=jp(130); g.textAlign='left'; g.fillText(r0[0],150,y+90);
    g.fillStyle='#333'; g.font=en(54,900); g.fillText(r0[1],360,y+40);
    g.fillStyle='#666'; g.font=en(44,700); g.fillText(r0[2],360,y+105);
    // tiny icon box
    g.fillStyle='#fff'; g.beginPath(); g.roundRect(w-250,y+10,120,120,18); g.fill(); g.strokeStyle=r0[4]; g.stroke();
  });

  // little "SAFE?" sticker
  g.save(); g.translate(w/2,h-150); g.rotate(-0.06);
  g.fillStyle='#2F6B4F'; g.beginPath(); g.roundRect(-220,-55,440,110,20); g.fill();
  g.fillStyle='#fff'; g.font='900 54px Fredoka, Nunito, sans-serif'; g.textAlign='center'; g.textBaseline='middle';
  g.fillText('SCAN THE BACK!',0,4);
  g.restore();
 });

 const leftPaper = add(new T.PlaneGeometry(0.96,1.32),new T.MeshStandardMaterial({map:leftTex,roughness:.9}),-0.53,0.09,0,false,book);
 leftPaper.rotation.x=-Math.PI/2; leftPaper.rotation.z=0.04;
 const rightPaper = add(new T.PlaneGeometry(0.96,1.32),new T.MeshStandardMaterial({map:rightTex,roughness:.9}),0.53,0.09,0,false,book);
 rightPaper.rotation.x=-Math.PI/2; rightPaper.rotation.z=-0.04;

 // cover title on front edge visible a bit
 const coverTitle=add(new T.PlaneGeometry(0.9,0.25),new T.MeshBasicMaterial({map:tex(512,140,(g,w,h)=>{
  g.fillStyle='#2F6B4F'; g.fillRect(0,0,w,h); g.fillStyle='#fff'; g.font='900 64px Fredoka, Nunito, sans-serif'; g.textAlign='center'; g.textBaseline='middle'; g.fillText('Salam Tokyo',w/2,h/2+4);
 })}),0,0.031,0.76,false,book); coverTitle.rotation.x=-Math.PI/2;

 // bookmark ribbon
 B(0.08,0.01,0.7,M('#E8574A'),0.15,0.095,0.42,book);

 // small props around book for realism
 add(new T.CylinderGeometry(.06,.06,.18,24),M('#F2C94C', {roughness:.35, metalness:.1}),-1.05,0.82,-1.0);
 add(new T.CylinderGeometry(.065,.065,.02,24),M('#E6B84A',{roughness:.35}),-1.05,0.92,-1.0);
 // pen
 const pen=add(new T.CylinderGeometry(.018,.018,.7,12),M('#2B4C9B'),1.1,0.79,-1.1); pen.rotation.z=Math.PI/2; pen.rotation.y=.35;
 add(new T.CylinderGeometry(.02,.02,.12,12),M('#E8D8B8'),1.45,0.79,-0.98).rotation.z=Math.PI/2;
 // snack crumbs / note
 const note=add(new T.PlaneGeometry(.45,.32),new T.MeshStandardMaterial({map:tex(256,180,(g,w,h)=>{g.fillStyle='#FFF7BF';g.fillRect(0,0,w,h);g.fillStyle='#D85A4A';g.font='800 42px Nunito';g.textAlign='center';g.fillText('CHECK',w/2,72);g.fillText('豚 = pork',w/2,126);}),roughness:.9}),1.35,0.735,-1.75,false); note.rotation.x=-Math.PI/2; note.rotation.z=-0.18;

 // warm key + fill lights
 spot('#fff2d8',18, -1.5,3.2,1.2, 0,0.7,-1.4, .7, true);
 spot('#ffe8c8',10, 2.0,2.8,0.8, 0.2,0.7,-1.2, .8, false);
 const glow=add(new T.CircleGeometry(.9,40),new T.MeshBasicMaterial({color:'#fff3d8',transparent:true,opacity:.08}),0,0.725,-1.35,false); glow.rotation.x=-Math.PI/2;

 const sparkles=[]; for(let i=0;i<8;i++){const p=add(new T.SphereGeometry(.025,.01,.01),new T.MeshBasicMaterial({color:'#F7D86A',transparent:true,opacity:.0}),-0.8+i*0.22,1.05+ (i%3)*0.08,-1.1 - (i%2)*0.2); sparkles.push(p);}
 return {anime(tt){
  sparkles.forEach((p,i)=>{p.position.y=1.0 + (i%3)*0.08 + Math.sin(tt*1.6+i)*0.03; p.material.opacity=0.25+0.25*Math.sin(tt*2+i);});
  glow.material.opacity=0.06+0.02*Math.sin(tt*1.2);
 }};
};
