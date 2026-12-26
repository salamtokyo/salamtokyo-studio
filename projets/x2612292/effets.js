// x2612292 « WUDU AT THE SINK » : l'eau qui gicle du lavabo et la flaque par terre, visibles dès la 1re image.
export default ({g,t,W,H,scene,plan,u}) => {
  if (scene > 1) return;
  const cx = W * 0.4, cy = H * 0.56;
  g.save();
  // flaque qui grandit
  const k = Math.min(1, 0.55 + t * 0.05);
  const fl = g.createRadialGradient(W * 0.45, H * 0.9, 0, W * 0.45, H * 0.9, W * 0.5 * k);
  fl.addColorStop(0, 'rgba(150,205,240,0.55)'); fl.addColorStop(1, 'rgba(150,205,240,0)');
  g.fillStyle = fl; g.beginPath(); g.ellipse(W * 0.45, H * 0.9, W * 0.5 * k, H * 0.05 * k, 0, 0, Math.PI * 2); g.fill();
  // gouttes qui giclent (scène 0 surtout)
  const n = scene === 0 ? 46 : 14;
  for (let i = 0; i < n; i++) {
    const s = i * 12.9898, ph = (t * (0.9 + (i % 5) * 0.12) + (Math.sin(s) * 0.5 + 0.5)) % 1;
    const ang = -Math.PI / 2 + Math.sin(s * 3.1) * 1.25, v = W * (0.18 + (i % 7) * 0.025);
    const x = cx + Math.cos(ang) * v * ph, y = cy + Math.sin(ang) * v * ph + H * 0.22 * ph * ph;
    const r = W * (0.006 + (i % 3) * 0.003) * (1 - ph * 0.4);
    g.fillStyle = `rgba(120,190,235,${0.85 * (1 - ph)})`; g.beginPath(); g.ellipse(x, y, r, r * 1.4, ang, 0, Math.PI * 2); g.fill();
    g.fillStyle = `rgba(255,255,255,${0.7 * (1 - ph)})`; g.beginPath(); g.arc(x - r * 0.3, y - r * 0.4, r * 0.35, 0, Math.PI * 2); g.fill();
  }
  g.restore();
};
