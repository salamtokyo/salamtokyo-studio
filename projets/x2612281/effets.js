export default ({g,t,W,H,scene,plan,u}) => {
  if (scene !== 0 || (plan !== 0 && plan !== 1)) return;
  const E = x => { x = Math.max(0, Math.min(1, x)); return x * x * (3 - 2 * x); };
  const a = plan === 0 ? E(u / 0.16) : 1 - E(u / 0.8);
  if (a <= 0.01) return;

  const w = W * 0.38;
  const h = w * 0.78;
  const cx = W * (plan === 0 ? 0.7 : 0.71 + u * 0.04);
  const cy = H * (plan === 0 ? 0.69 : 0.7 + u * 0.03) + Math.sin(t * 2.1) * H * 0.004;
  const tilt = (plan === 0 ? -0.11 : -0.11 + u * 0.12) + Math.sin(t * 1.6) * 0.014;
  const sc = plan === 0 ? 0.94 + 0.06 * E(u / 0.35) : 1;

  g.save();
  g.globalAlpha = a;
  g.translate(cx, cy);
  g.rotate(tilt);
  g.scale(sc, sc);

  g.save();
  g.translate(w * 0.025, h * 0.04);
  g.fillStyle = 'rgba(12,10,8,0.22)';
  chemin(g, w, h);
  g.fill();
  g.restore();

  const papier = g.createLinearGradient(-w * 0.6, -h * 0.6, w * 0.6, h * 0.6);
  papier.addColorStop(0, '#ffffff');
  papier.addColorStop(0.42, '#fbfbf9');
  papier.addColorStop(0.78, '#f1f0ea');
  papier.addColorStop(1, '#e5e3db');
  chemin(g, w, h);
  g.fillStyle = papier;
  g.fill();

  g.save();
  chemin(g, w, h);
  g.clip();

  facet(g, [[-w*.52,-h*.52],[w*.04,-h*.46],[-w*.14,h*.06],[-w*.52,h*.20]], 'rgba(255,255,255,0.85)');
  facet(g, [[w*.04,-h*.46],[w*.52,-h*.52],[w*.52,-h*.04],[-w*.14,h*.06]], 'rgba(95,102,115,0.09)');
  facet(g, [[-w*.52,h*.20],[-w*.14,h*.06],[w*.12,h*.52],[-w*.52,h*.52]], 'rgba(105,112,125,0.11)');
  facet(g, [[w*.52,-h*.04],[w*.52,h*.52],[w*.12,h*.52],[-w*.14,h*.06]], 'rgba(255,255,255,0.65)');
  facet(g, [[-w*.14,h*.06],[w*.52,-h*.04],[w*.34,h*.22]], 'rgba(90,98,112,0.10)');
  facet(g, [[-w*.52,-h*.12],[-w*.14,h*.06],[-w*.34,h*.52],[-w*.52,h*.52]], 'rgba(255,255,255,0.55)');

  const pli = (x1,y1,x2,y2,qx,qy,f) => {
    g.save();
    g.translate(-1.4, -1.4);
    g.beginPath(); g.moveTo(x1,y1); g.quadraticCurveTo(qx,qy,x2,y2);
    g.strokeStyle = 'rgba(255,255,255,0.85)'; g.lineWidth = Math.max(1.4, w*0.005); g.stroke();
    g.restore();
    g.beginPath(); g.moveTo(x1,y1); g.quadraticCurveTo(qx,qy,x2,y2);
    g.strokeStyle = `rgba(88,94,106,${0.20*f})`; g.lineWidth = Math.max(1.2, w*0.0045); g.stroke();
  };
  pli(-w*.5, -h*.44, -w*.14, h*.06, -w*.36, -h*.20, 1);
  pli(w*.04, -h*.5, -w*.14, h*.06, w*.02, -h*.18, 1.1);
  pli(-w*.14, h*.06, w*.5, -h*.04, w*.14, h*.04, 0.9);
  pli(-w*.14, h*.06, w*.12, h*.5, -w*.02, h*.28, 0.8);
  pli(-w*.48, h*.18, -w*.14, h*.06, -w*.32, h*.10, 0.6);
  pli(w*.5, h*.02, w*.28, h*.5, w*.44, h*.22, 0.55);

  g.save();
  g.strokeStyle = 'rgba(150,150,145,0.24)';
  g.lineWidth = 1.2;
  g.setLineDash([3, 5]);
  g.strokeRect(-w*.44, -h*.41, w*.88, h*.82);
  g.restore();

  for (let i = 0; i < 130; i++) {
    const px = -w*.5 + ((i * 79 + 13) % 1000) / 1000 * w;
    const py = -h*.5 + ((i * 137 + 41) % 1000) / 1000 * h;
    g.fillStyle = i % 3 ? 'rgba(120,118,110,0.06)' : 'rgba(255,255,255,0.6)';
    g.fillRect(px, py, 1.5 + (i % 2), 1);
  }
  g.restore();

  chemin(g, w, h);
  g.strokeStyle = 'rgba(150,150,145,0.55)';
  g.lineWidth = 1.6;
  g.stroke();

  g.save();
  g.beginPath();
  g.moveTo(w*.5, -h*.5); g.lineTo(w*.5 - w*.17, -h*.5 + h*.01); g.lineTo(w*.5 - w*.01, -h*.5 + h*.21);
  g.closePath();
  g.shadowColor = 'rgba(0,0,0,0.18)'; g.shadowBlur = 8; g.shadowOffsetX = -3; g.shadowOffsetY = 3;
  g.fillStyle = '#ffffff'; g.fill();
  g.shadowColor = 'transparent';
  g.strokeStyle = 'rgba(130,130,125,0.45)'; g.lineWidth = 1.5; g.stroke();
  g.restore();

  const px = -w*0.02;
  const py = -h*0.02;
  const R = Math.min(w, h) * 0.265;
  const trait = (dessin, lw, couleur, alpha) => {
    g.save();
    g.strokeStyle = couleur;
    g.globalAlpha = a * alpha;
    g.lineWidth = lw;
    g.lineCap = 'round';
    g.lineJoin = 'round';
    dessin(g);
    g.stroke();
    g.restore();
  };
  const feutre = (dessin, lw) => {
    trait(dessin, lw, 'rgba(16,16,16,1)', 0.95);
    g.save(); g.translate(w*0.003, -w*0.002);
    trait(dessin, lw*0.55, 'rgba(30,30,30,1)', 0.36);
    g.restore();
  };

  feutre(c => {
    c.moveTo(px - R*.74, py - R*.62);
    c.quadraticCurveTo(px - R*1.04, py - R*1.18, px - R*1.06, py - R*1.12);
    c.quadraticCurveTo(px - R*1.02, py - R*.58, px - R*.42, py - R*.88);
  }, w*.015);
  feutre(c => {
    c.moveTo(px + R*.74, py - R*.62);
    c.quadraticCurveTo(px + R*1.04, py - R*1.18, px + R*1.06, py - R*1.12);
    c.quadraticCurveTo(px + R*1.02, py - R*.58, px + R*.42, py - R*.88);
  }, w*.015);
  feutre(c => {
    c.moveTo(px - R*.84, py - R*.76);
    c.lineTo(px - R*.98, py - R*1.03);
    c.moveTo(px + R*.84, py - R*.76);
    c.lineTo(px + R*.98, py - R*1.03);
  }, w*.008);

  feutre(c => {
    const n = 28;
    for (let i = 0; i <= n; i++) {
      const A = i / n * Math.PI * 2 - Math.PI / 2;
      const rr = R * (1 + 0.022 * Math.sin(A * 3 + 0.7) + 0.012 * Math.cos(A * 5));
      const X = px + Math.cos(A) * rr;
      const Y = py + Math.sin(A) * rr * 0.96;
      i ? c.lineTo(X, Y) : c.moveTo(X, Y);
    }
    c.closePath();
  }, w*.017);

  g.save();
  g.fillStyle = '#141414';
  g.globalAlpha = a * 0.95;
  g.beginPath(); g.ellipse(px - R*.34, py - R*.17, R*.078, R*.095, -0.1, 0, Math.PI*2); g.fill();
  g.beginPath(); g.ellipse(px + R*.34, py - R*.17, R*.078, R*.095, 0.1, 0, Math.PI*2); g.fill();
  g.restore();

  feutre(c => {
    c.ellipse(px, py + R*.25, R*.37, R*.26, 0, 0, Math.PI*2);
  }, w*.014);
  g.save();
  g.fillStyle = '#141414';
  g.globalAlpha = a * 0.95;
  g.beginPath(); g.ellipse(px - R*.14, py + R*.25, R*.055, R*.085, 0, 0, Math.PI*2); g.fill();
  g.beginPath(); g.ellipse(px + R*.14, py + R*.25, R*.055, R*.085, 0, 0, Math.PI*2); g.fill();
  g.restore();

  feutre(c => {
    c.moveTo(px - R*.10, py + R*.57);
    c.quadraticCurveTo(px, py + R*.68, px + R*.10, py + R*.57);
  }, w*.011);

  const s = Math.min(w, h) * 0.61;
  const barre = (x1,y1,x2,y2,dx,dy) => c => {
    c.moveTo(x1 + dx, y1 + dy);
    c.bezierCurveTo(x1 + (x2-x1)*.34 + 4, y1 + (y2-y1)*.34 - 3,
                    x1 + (x2-x1)*.67 - 3, y1 + (y2-y1)*.67 + 4,
                    x2 + dx, y2 + dy);
  };
  trait(barre(px-s, py-s, px+s, py+s, 0, 0), w*.055, 'rgba(212,22,22,1)', 0.94);
  trait(barre(px+s, py-s, px-s, py+s, 0, 0), w*.055, 'rgba(212,22,22,1)', 0.94);
  trait(barre(px-s, py-s, px+s, py+s, 3, -2), w*.028, 'rgba(240,58,38,1)', 0.42);
  trait(barre(px+s, py-s, px-s, py+s, -3, 2), w*.028, 'rgba(240,58,38,1)', 0.42);

  g.restore();
};

function chemin(c, w, h) {
  const x = -w/2, y = -h/2, X = w/2, Y = h/2;
  const P = [
    [x+w*.05, y-h*.012], [x+w*.28, y+h*.014], [x+w*.52, y-h*.016], [x+w*.75, y+h*.010], [X-w*.03, y-h*.006],
    [X+w*.010, y+h*.30], [X-w*.012, y+h*.68], [X+w*.006, Y-h*.04],
    [X-w*.24, Y+h*.012], [X-w*.56, Y-h*.014], [x+w*.30, Y+h*.010], [x+w*.03, Y-h*.010],
    [x-w*.012, y+h*.70], [x+w*.012, y+h*.34], [x-w*.008, y+h*.06]
  ];
  const mid = (p, q) => [(p[0]+q[0])/2, (p[1]+q[1])/2];
  c.beginPath();
  const m = mid(P[P.length-1], P[0]);
  c.moveTo(m[0], m[1]);
  for (let i = 0; i < P.length; i++) {
    const p = P[i], n = mid(p, P[(i+1)%P.length]);
    c.quadraticCurveTo(p[0], p[1], n[0], n[1]);
  }
  c.closePath();
}

function facet(c, pts, couleur) {
  c.beginPath();
  pts.forEach((p, i) => i ? c.lineTo(p[0], p[1]) : c.moveTo(p[0], p[1]));
  c.closePath();
  c.fillStyle = couleur;
  c.fill();
}
