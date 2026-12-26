export default ({g,t,W,H,scene,plan,u}) => {
  // serviette cochonne : visible quand Yusuf brandit son dessin (début scène 1)
  const show = (scene === 0 && (plan === 0 || plan === 1));
  if (!show) return;
  const fadeIn = Math.min(1, u / 0.25);
  const fadeOut = plan === 1 ? Math.max(0, 1 - (u - 1.2) / 0.8) : 1;
  const a = Math.max(0, Math.min(1, fadeIn * fadeOut));
  if (a <= 0.01) return;

  const bob = Math.sin(t * 2.2) * H * 0.006;
  const tilt = -0.12 + Math.sin(t * 1.7) * 0.015;
  const w = W * 0.34;
  const h = w * 0.78;
  const x = W * 0.58;
  const y = H * 0.46 + bob;

  g.save();
  g.globalAlpha = a;
  g.translate(x, y);
  g.rotate(tilt);

  // ombre
  g.save();
  g.translate(10, 14);
  g.fillStyle = 'rgba(0,0,0,0.18)';
  drawNapkin(g, w, h, true);
  g.restore();

  // serviette
  drawNapkin(g, w, h, false);

  // texture papier
  g.save();
  g.beginPath();
  napkinPath(g, w, h);
  g.clip();
  for (let i = 0; i < 140; i++) {
    const px = -w/2 + (i * 37 % (w));
    const py = -h/2 + (i * 53 % (h));
    g.fillStyle = `rgba(180,170,150,${0.04 + (i%5)*0.01})`;
    g.fillRect(px, py, 2 + (i%3), 1);
  }
  // plis
  g.strokeStyle = 'rgba(160,150,130,0.35)';
  g.lineWidth = 2;
  const folds = [[-0.28,-0.35,0.05,0.32], [0.18,-0.28,0.25,0.25], [-0.05,-0.1,0.1,0.38], [-0.35,0.05,-0.1,-0.2]];
  folds.forEach(f=>{
    g.beginPath();
    g.moveTo(f[0]*w, f[1]*h);
    g.quadraticCurveTo((f[0]+f[2])*0.3*w, (f[1]+f[3])*0.2*h, f[2]*w, f[3]*h);
    g.stroke();
  });
  // ombres de froissement
  g.strokeStyle = 'rgba(120,110,95,0.18)';
  g.lineWidth = 3;
  g.beginPath(); g.moveTo(-w*0.15,-h*0.3); g.lineTo(w*0.02,h*0.05); g.lineTo(-w*0.08,h*0.35); g.stroke();
  g.beginPath(); g.moveTo(w*0.25,-h*0.1); g.lineTo(w*0.05,h*0.15); g.stroke();
  g.restore();

  // dessin de cochon rond (feutre)
  const cx = -w*0.02;
  const cy = -h*0.02;
  const R = Math.min(w,h) * 0.23;
  g.save();
  g.lineCap = 'round';
  g.lineJoin = 'round';

  // oreilles
  g.fillStyle = '#f2a8b3';
  g.strokeStyle = '#7a4a52';
  g.lineWidth = Math.max(2, w*0.012);
  g.beginPath(); g.moveTo(cx-R*0.75, cy-R*0.75); g.lineTo(cx-R*1.05, cy-R*1.15); g.lineTo(cx-R*0.35, cy-R*0.92); g.closePath(); g.fill(); g.stroke();
  g.beginPath(); g.moveTo(cx+R*0.75, cy-R*0.75); g.lineTo(cx+R*1.05, cy-R*1.15); g.lineTo(cx+R*0.35, cy-R*0.92); g.closePath(); g.fill(); g.stroke();

  // tête ronde
  g.fillStyle = '#f7bfd0';
  g.strokeStyle = '#7a4a52';
  g.lineWidth = Math.max(2.5, w*0.016);
  g.beginPath(); g.arc(cx, cy, R, 0, Math.PI*2); g.fill(); g.stroke();

  // taches joues
  g.fillStyle = 'rgba(235,120,140,0.25)';
  g.beginPath(); g.arc(cx-R*0.55, cy+R*0.1, R*0.18, 0, Math.PI*2); g.fill();
  g.beginPath(); g.arc(cx+R*0.55, cy+R*0.1, R*0.18, 0, Math.PI*2); g.fill();

  // yeux
  g.fillStyle = '#3a2a2a';
  g.beginPath(); g.arc(cx-R*0.32, cy-R*0.15, R*0.09, 0, Math.PI*2); g.fill();
  g.beginPath(); g.arc(cx+R*0.32, cy-R*0.15, R*0.09, 0, Math.PI*2); g.fill();
  g.fillStyle = '#fff';
  g.beginPath(); g.arc(cx-R*0.29, cy-R*0.18, R*0.03, 0, Math.PI*2); g.fill();
  g.beginPath(); g.arc(cx+R*0.35, cy-R*0.18, R*0.03, 0, Math.PI*2); g.fill();

  // groin
  g.fillStyle = '#f09db2';
  g.strokeStyle = '#7a4a52';
  g.lineWidth = Math.max(2, w*0.012);
  g.beginPath(); g.ellipse(cx, cy+R*0.28, R*0.38, R*0.26, 0, 0, Math.PI*2); g.fill(); g.stroke();
  g.fillStyle = '#8a4f5d';
  g.beginPath(); g.ellipse(cx-R*0.12, cy+R*0.28, R*0.07, R*0.09, 0, 0, Math.PI*2); g.fill();
  g.beginPath(); g.ellipse(cx+R*0.12, cy+R*0.28, R*0.07, R*0.09, 0, 0, Math.PI*2); g.fill();

  // bouche
  g.strokeStyle = '#7a4a52';
  g.lineWidth = Math.max(1.5, w*0.008);
  g.beginPath(); g.arc(cx, cy+R*0.55, R*0.12, 0.1*Math.PI, 0.9*Math.PI); g.stroke();

  // grosse croix rouge au feutre
  g.strokeStyle = '#d91f1f';
  g.lineWidth = Math.max(6, w*0.04);
  g.lineCap = 'round';
  const s = R * 1.25;
  g.beginPath(); g.moveTo(cx-s, cy-s); g.lineTo(cx+s, cy+s); g.stroke();
  g.beginPath(); g.moveTo(cx+s, cy-s); g.lineTo(cx-s, cy+s); g.stroke();
  // deuxième passage feutre (aspect marqueur)
  g.strokeStyle = 'rgba(220,30,30,0.55)';
  g.lineWidth = Math.max(4, w*0.025);
  g.beginPath(); g.moveTo(cx-s*0.95, cy-s*0.9); g.lineTo(cx+s*0.92, cy+s*0.95); g.stroke();
  g.beginPath(); g.moveTo(cx+s*0.9, cy-s*0.95); g.lineTo(cx-s*0.95, cy+s*0.9); g.stroke();

  // cercle rouge interdit
  g.strokeStyle = '#d91f1f';
  g.lineWidth = Math.max(5, w*0.03);
  g.beginPath(); g.arc(cx, cy, R*1.35, 0, Math.PI*2); g.stroke();

  g.restore();

  // petit coin plié
  g.save();
  g.beginPath(); g.moveTo(w*0.5, -h*0.5); g.lineTo(w*0.22, -h*0.5); g.lineTo(w*0.5, -h*0.18); g.closePath();
  g.fillStyle = '#efe8d8'; g.fill();
  g.strokeStyle = 'rgba(160,150,130,0.5)'; g.lineWidth=1.5; g.stroke();
  g.restore();

  g.restore();

  function napkinPath(ctx, w, h) {
    const x0=-w/2, y0=-h/2, x1=w/2, y1=h/2, r=w*0.04;
    ctx.moveTo(x0+r, y0);
    ctx.lineTo(x1-r- w*0.18, y0);
    // bord supérieur irrégulier
    ctx.quadraticCurveTo(x1-r-w*0.06, y0+2, x1-r, y0+6);
    ctx.lineTo(x1, y0+r+10);
    ctx.quadraticCurveTo(x1-2, y0+h*0.25, x1+1, y0+h*0.45);
    ctx.quadraticCurveTo(x1-3, y0+h*0.7, x1, y1-r);
    ctx.quadraticCurveTo(x1-r, y1, x1-r-5, y1-1);
    ctx.lineTo(x0+r+10, y1);
    ctx.quadraticCurveTo(x0+w*0.25, y1+3, x0+r, y1);
    ctx.quadraticCurveTo(x0, y1-r, x0+2, y1-r-10);
    ctx.lineTo(x0, y0+r+8);
    ctx.quadraticCurveTo(x0+3, y0+h*0.3, x0-1, y0+r);
    ctx.quadraticCurveTo(x0, y0, x0+r, y0);
    ctx.closePath();
  }
  function drawNapkin(ctx, w, h, shadowOnly) {
    ctx.beginPath();
    napkinPath(ctx, w, h);
    if (shadowOnly) { ctx.fill(); return; }
    const paper = ctx.createLinearGradient(-w/2, -h/2, w/2, h/2);
    paper.addColorStop(0, '#fbf7ef');
    paper.addColorStop(0.5, '#f3ede0');
    paper.addColorStop(1, '#ece3d0');
    ctx.fillStyle = paper;
    ctx.fill();
    ctx.strokeStyle = 'rgba(170,160,140,0.7)';
    ctx.lineWidth = 2.5;
    ctx.stroke();
  }
};
