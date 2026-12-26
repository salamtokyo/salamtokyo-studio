export default ({g,t,W,H,scene,plan,u}) => {
  const E = (a,b)=>{const x=Math.max(0,Math.min(1,(u-a)/(b-a)));return x*x*(3-2*x)};
  const fade = (a,b,c,d)=>E(a,b)*(1-E(c,d));

  // --- PHONE SCREEN (plans 0-1): cute fish app screen "HAPPY SEA FRIEND" ---
  if (scene===0 && (plan===0 || plan===1)) {
    const big = plan===1;
    const a = big ? fade(0,.25,2.2,2.9) : fade(.15,.5,3.2,3.9);
    if (a>0.01) {
      g.save();
      g.globalAlpha = a;
      const pw = big ? W*0.62 : W*0.34;
      const ph = pw*1.85;
      const px = big ? W*0.5 : W*0.72;
      const py = big ? H*0.48 : H*0.46;
      const bob = Math.sin(t*2.2)* (big?6:3);
      g.translate(px, py+bob);
      g.rotate(big ? -0.03 : -0.12);
      // phone body
      const r = pw*0.12;
      const rr = (x,y,w,h,rad)=>{
        g.beginPath(); g.moveTo(x+rad,y); g.arcTo(x+w,y,x+w,y+h,rad); g.arcTo(x+w,y+h,x,y+h,rad);
        g.arcTo(x,y+h,x,y,rad); g.arcTo(x,y,x+w,y,rad); g.closePath();
      };
      g.shadowColor='rgba(0,0,0,.35)'; g.shadowBlur=30; g.shadowOffsetY=12;
      g.fillStyle='#1d232c'; rr(-pw/2,-ph/2,pw,ph,r); g.fill();
      g.shadowColor='transparent';
      // screen
      const m=pw*0.06, sw=pw-m*2, sh=ph-m*2.2;
      const sx=-sw/2, sy=-sh/2-ph*0.02;
      rr(sx,sy,sw,sh,r*0.55); g.save(); g.clip();
      // sea background
      const sea=g.createLinearGradient(0,sy,0,sy+sh);
      sea.addColorStop(0,'#9FE7F5'); sea.addColorStop(.45,'#66CFE8'); sea.addColorStop(1,'#2E9BC8');
      g.fillStyle=sea; g.fillRect(sx,sy,sw,sh);
      // bubbles
      for(let i=0;i<10;i++){
        const bx=sx+((i*97)%sw), by=sy+sh-((t*28+i*55)% (sh+40));
        g.fillStyle='rgba(255,255,255,'+(0.18+(i%3)*.06)+')';
        g.beginPath(); g.arc(bx,by,4+(i%4)*3,0,Math.PI*2); g.fill();
        g.strokeStyle='rgba(255,255,255,.35)'; g.lineWidth=1.2; g.stroke();
      }
      // waves
      g.strokeStyle='rgba(255,255,255,.35)'; g.lineWidth=3;
      for(let k=0;k<3;k++){g.beginPath(); for(let x=sx;x<=sx+sw;x+=6){const y=sy+sh*0.22+k*28+Math.sin(x*0.05+t*1.5+k)*5; x===sx?g.moveTo(x,y):g.lineTo(x,y);} g.stroke();}
      // cute fish
      const fx=0, fy=sy+sh*0.42 + Math.sin(t*2.4)*8;
      const flip = Math.sin(t*0.8)>0 ? 1 : -1;
      g.save(); g.translate(fx,fy); g.scale(flip* (big?1:0.95),(big?1:0.95));
      // tail
      g.fillStyle='#FFB36B'; g.beginPath(); g.moveTo(-sw*0.22,0); g.quadraticCurveTo(-sw*0.38,-sw*0.16,-sw*0.34,-sw*0.02);
      g.quadraticCurveTo(-sw*0.40,sw*0.12,-sw*0.22,sw*0.05); g.closePath(); g.fill();
      // body
      const body=g.createLinearGradient(-sw*0.2,-sw*0.2,sw*0.2,sw*0.2);
      body.addColorStop(0,'#FFD08A'); body.addColorStop(1,'#FF9A57');
      g.fillStyle=body; g.beginPath(); g.ellipse(0,0,sw*0.24,sw*0.17,0,0,Math.PI*2); g.fill();
      // fin
      g.fillStyle='#FFB977'; g.beginPath(); g.ellipse(-sw*0.02,sw*0.02,sw*0.07,sw*0.05,-0.4,0,Math.PI*2); g.fill();
      // stripes
      g.strokeStyle='rgba(255,255,255,.45)'; g.lineWidth=sw*0.025; g.lineCap='round';
      for(let k=-1;k<=1;k++){g.beginPath(); g.moveTo(k*sw*0.07,-sw*0.12); g.quadraticCurveTo(k*sw*0.07+6,0,k*sw*0.07,sw*0.12); g.stroke();}
      // eye
      g.fillStyle='#fff'; g.beginPath(); g.arc(sw*0.13,-sw*0.04,sw*0.045,0,Math.PI*2); g.fill();
      g.fillStyle='#2C3A47'; g.beginPath(); g.arc(sw*0.145,-sw*0.035,sw*0.022,0,Math.PI*2); g.fill();
      g.fillStyle='#fff'; g.beginPath(); g.arc(sw*0.152,-sw*0.045,sw*0.008,0,Math.PI*2); g.fill();
      // blush & smile
      g.fillStyle='rgba(255,120,130,.35)'; g.beginPath(); g.ellipse(sw*0.09,sw*0.03,sw*0.035,sw*0.02,0,0,Math.PI*2); g.fill();
      g.strokeStyle='#B4553A'; g.lineWidth=3; g.beginPath(); g.arc(sw*0.2,sw*0.01,sw*0.03,0.1,Math.PI-0.1); g.stroke();
      // little crown sparkle
      g.fillStyle='#7FE3A1'; g.font=`${sw*0.11}px sans-serif`; g.textAlign='center'; g.fillText('✦',-sw*0.18,-sw*0.18);
      g.restore();
      // seaweed
      for(let side of [-1,1]){
        g.strokeStyle= side<0?'#2FA46A':'#1F8E5A'; g.lineWidth=8; g.lineCap='round';
        g.beginPath();
        const baseX=sx+sw*(side<0?0.15:0.85), baseY=sy+sh;
        for(let y=0;y<sh*0.35;y+=8){const xx=baseX+Math.sin(t*1.8+y*0.06+side)*10; const yy=baseY-y; y===0?g.moveTo(xx,yy):g.lineTo(xx,yy);}
        g.stroke();
      }
      // label banner
      const by2=sy+sh*0.76;
      g.fillStyle='rgba(255,255,255,.92)'; rr(sx+sw*0.08,by2-sw*0.11,sw*0.84,sw*0.28,18); g.fill();
      g.strokeStyle='#2E9BC8'; g.lineWidth=4; g.stroke();
      g.fillStyle='#1F6F93'; g.textAlign='center'; g.textBaseline='middle';
      g.font=`900 ${sw*0.115}px Fredoka, Nunito, sans-serif`;
      g.fillText('HAPPY',0,by2-sw*0.01);
      g.font=`900 ${sw*0.135}px Fredoka, Nunito, sans-serif`;
      g.fillStyle='#167AA8'; g.fillText('SEA FRIEND',0,by2+sw*0.1);
      // sparkles
      g.fillStyle='#FFF6A8';
      for(let i=0;i<5;i++){const a2=t*1.5+i*1.2, R=sw*(0.3+i%2*0.08); const xx=Math.cos(a2)*R*0.7, yy=sy+sh*0.4+Math.sin(a2*1.3)*R*0.35; g.beginPath(); g.arc(xx,yy,3+(i%2)*2,0,Math.PI*2); g.fill();}
      g.restore();
      // notch / home
      g.fillStyle='#2a3038'; rr(-pw*0.18,-ph/2+m*0.2,pw*0.36,ph*0.035,12); g.fill();
      g.strokeStyle='rgba(255,255,255,.25)'; g.lineWidth=2; rr(-pw/2,-ph/2,pw,ph,r); g.stroke();
      g.restore();
    }
  }

  // --- ONIGIRI BACK LABEL (plan 4): closeup, white label, small ingredients, big 豚 ---
  if (scene===0 && plan===4) {
    const a = fade(0,.2,3.2,3.9);
    if (a>0.01) {
      g.save(); g.globalAlpha=a;
      // dim background slightly for focus
      g.fillStyle=`rgba(20,24,22,${0.28*a})`; g.fillRect(0,0,W,H);
      const cx=W*0.5, cy=H*0.52 + Math.sin(t*1.8)*4;
      const s = Math.min(W,H)*0.42;
      g.translate(cx,cy);
      // shadow
      g.fillStyle='rgba(0,0,0,.2)'; g.beginPath(); g.ellipse(0,s*0.72,s*0.78,s*0.18,0,0,Math.PI*2); g.fill();
      // nori (back side visible, mostly nori)
      g.fillStyle='#243128'; 
      const rr=(x,y,w,h,rad)=>{g.beginPath(); g.moveTo(x+rad,y); g.arcTo(x+w,y,x+w,y+h,rad); g.arcTo(x+w,y+h,x,y+h,rad); g.arcTo(x,y+h,x,y,rad); g.arcTo(x,y,x+w,y,rad); g.closePath();};
      rr(-s*0.62,s*0.05,s*1.24,s*0.62,s*0.08); g.fill();
      // nori texture
      g.strokeStyle='rgba(255,255,255,.05)'; g.lineWidth=2;
      for(let i=0;i<18;i++){g.beginPath(); g.moveTo(-s*0.58,s*0.1+i*s*0.03); g.lineTo(s*0.58,s*0.1+i*s*0.03); g.stroke();}
      // rice triangle body
      g.fillStyle='#F6F1E6'; g.strokeStyle='#DDD5C4'; g.lineWidth=4;
      g.beginPath();
      g.moveTo(0,-s*0.72);
      g.quadraticCurveTo(s*0.18,-s*0.62,s*0.62,s*0.18);
      g.quadraticCurveTo(s*0.68,s*0.34,s*0.52,s*0.34);
      g.lineTo(-s*0.52,s*0.34);
      g.quadraticCurveTo(-s*0.68,s*0.34,-s*0.62,s*0.18);
      g.quadraticCurveTo(-s*0.18,-s*0.62,0,-s*0.72);
      g.closePath(); g.fill(); g.stroke();
      // rice grains hint
      g.fillStyle='rgba(210,200,175,.55)';
      for(let i=0;i<90;i++){const rx=(Math.sin(i*2.7)*0.42)*s, ry=(-0.1+Math.cos(i*1.9)*0.32)*s; if(ry < s*0.2 && Math.abs(rx) < s*(0.52-ry*0.35)) {g.beginPath(); g.ellipse(rx,ry,3,2,(i%5),0,Math.PI*2); g.fill();}}
      // white label on back
      g.save();
      g.shadowColor='rgba(0,0,0,.15)'; g.shadowBlur=10; g.shadowOffsetY=4;
      g.fillStyle='#FFFFFF'; rr(-s*0.38,-s*0.28,s*0.76,s*0.58,s*0.03); g.fill();
      g.shadowColor='transparent';
      g.strokeStyle='#D8D8D2'; g.lineWidth=2; rr(-s*0.38,-s*0.28,s*0.76,s*0.58,s*0.03); g.stroke();
      // small ingredient text
      g.fillStyle='#555'; g.textAlign='left'; g.textBaseline='top';
      g.font=`500 ${s*0.055}px "Noto Sans CJK JP", Nunito, sans-serif`;
      const lines=['原材料名：米(国産)、具','(豚肉、たれ、しょうゆ、','砂糖、香辛料)、海苔/調味料','内容量: 1個  保存: 要冷蔵'];
      lines.forEach((ln,i)=> g.fillText(ln,-s*0.33,-s*0.23+i*s*0.065));
      // divider
      g.strokeStyle='#CC3333'; g.lineWidth=2; g.beginPath(); g.moveTo(-s*0.32,s*0.02); g.lineTo(s*0.32,s*0.02); g.stroke();
      // big 豚
      g.fillStyle='#C62828'; g.textAlign='center'; g.textBaseline='middle';
      g.font=`900 ${s*0.34}px "Noto Sans CJK JP", sans-serif`;
      g.fillText('豚',0,s*0.17);
      // small "pork" under
      g.fillStyle='#C62828'; g.font=`800 ${s*0.07}px Nunito, sans-serif`;
      g.fillText('PORK',0,s*0.36);
      g.restore();
      // top fold highlight
      g.strokeStyle='rgba(255,255,255,.6)'; g.lineWidth=3; g.beginPath(); g.moveTo(-s*0.05,-s*0.68); g.lineTo(0,-s*0.55); g.lineTo(s*0.05,-s*0.68); g.stroke();
      // callout label
      const pulse = 0.9 + Math.sin(t*4)*0.04;
      g.save(); g.scale(pulse,pulse);
      g.fillStyle='#C62828'; rr(-s*0.52,-s*0.98,s*1.04,s*0.2,s*0.1); g.fill();
      g.fillStyle='#fff'; g.textAlign='center'; g.textBaseline='middle';
      g.font=`900 ${s*0.1}px Nunito, sans-serif`;
      g.fillText('CHECK THE BACK',0,-s*0.88);
      g.restore();
      g.restore();
    }
  }
};
