// x2612281 « HE ASKED FOR NO PORK » : accroche, serviette au cochon barré, gros plan du bol au porc.
export default ({g,t,W,H,scene,plan,u}) => {
  const E = x => { x = Math.max(0, Math.min(1, x)); return x * x * (3 - 2 * x); };
  if (scene === 0 && t < 3.2) accroche(g, W, H, 1 - E((t - 2.6) / 0.5));
  if (scene === 0 && (plan === 0 || plan === 1)) {
    const a = plan === 0 ? 1 : 1 - E((u - 0.1) / 0.4);
    if (a > 0.01) serviette(g, W, H, t, a);
  }
  if (scene === 0 && (plan === 5 || plan === 6)) {
    const a = plan === 6 ? 1 : E((u - 3.4) / 0.5);
    if (a > 0.01) telephone(g, W, H, plan === 6 ? u : 0, a);
  }
  if (scene === 0 && plan === 1) {
    const a = E((u - 0.5) / 0.35) * (1 - E((u - 3.8) / 0.4));
    if (a > 0.01) bol(g, W, H, t, a, 0.75 + 0.25 * E((u - 0.5) / 0.35));
  }
};

function accroche(g, W, H, a) {
  if (a <= 0.01) return;
  const L = ['HE ASKED FOR NO PORK.', 'HE GOT PORK.'];
  let fs = W * 0.105;
  g.save(); g.globalAlpha = a; g.textAlign = 'center'; g.textBaseline = 'middle';
  g.font = `900 ${fs}px Fredoka, Nunito, sans-serif`;
  const m = Math.max(...L.map(l => g.measureText(l).width));
  if (m > W * 0.92) { fs *= W * 0.92 / m; g.font = `900 ${fs}px Fredoka, Nunito, sans-serif`; }
  const y0 = H * 0.27, dy = fs * 1.12;
  const bw = Math.max(...L.map(l => g.measureText(l).width)) + fs * 0.9, bh = dy * 2 + fs * 0.5;
  g.fillStyle = 'rgba(20,28,24,0.78)'; rond(g, W / 2 - bw / 2, y0 - fs * 0.85, bw, bh, fs * 0.4); g.fill();
  L.forEach((l, i) => {
    const y = y0 + i * dy;
    g.lineJoin = 'round'; g.lineWidth = fs * 0.14; g.strokeStyle = '#1F2A24'; g.strokeText(l, W / 2, y);
    g.fillStyle = i ? '#FF5A4E' : '#F2C94C'; g.fillText(l, W / 2, y);
  });
  g.restore();
}

function serviette(g, W, H, t, a) {
  const w = W * 0.44, h = w * 0.82, cx = W * 0.70, cy = H * 0.69 + Math.sin(t * 2.1) * H * 0.004;
  g.save(); g.globalAlpha = a; g.translate(cx, cy); g.rotate(-0.08 + Math.sin(t * 1.6) * 0.012);
  g.fillStyle = 'rgba(12,10,8,0.25)'; rond(g, -w / 2 + w * 0.03, -h / 2 + h * 0.04, w, h, w * 0.05); g.fill();
  g.fillStyle = '#FFFFFF'; rond(g, -w / 2, -h / 2, w, h, w * 0.05); g.fill();
  g.strokeStyle = 'rgba(90,98,112,0.18)'; g.lineWidth = w * 0.006;
  g.beginPath(); g.moveTo(-w * 0.5, 0); g.lineTo(w * 0.5, 0); g.moveTo(0, -h * 0.5); g.lineTo(0, h * 0.5); g.stroke();
  const R = h * 0.36;
  // tête de cochon
  g.fillStyle = '#F7A8B8'; g.strokeStyle = '#2A1E18'; g.lineWidth = w * 0.018; g.lineJoin = 'round';
  [[-1], [1]].forEach(([s]) => { g.beginPath(); g.moveTo(s * R * 0.35, -R * 0.78); g.lineTo(s * R * 0.95, -R * 1.05); g.lineTo(s * R * 0.82, -R * 0.35); g.closePath(); g.fill(); g.stroke(); });
  g.beginPath(); g.arc(0, 0, R * 0.9, 0, Math.PI * 2); g.fill(); g.stroke();
  g.fillStyle = '#F07F98'; g.beginPath(); g.ellipse(0, R * 0.22, R * 0.42, R * 0.3, 0, 0, Math.PI * 2); g.fill(); g.stroke();
  g.fillStyle = '#2A1E18';
  [-1, 1].forEach(s => { g.beginPath(); g.ellipse(s * R * 0.15, R * 0.22, R * 0.07, R * 0.11, 0, 0, Math.PI * 2); g.fill(); });
  [-1, 1].forEach(s => { g.beginPath(); g.arc(s * R * 0.36, -R * 0.3, R * 0.09, 0, Math.PI * 2); g.fill(); });
  // cercle barré rouge
  g.strokeStyle = '#E02424'; g.lineWidth = w * 0.06; g.lineCap = 'round';
  g.beginPath(); g.arc(0, -R * 0.05, R * 1.22, 0, Math.PI * 2); g.stroke();
  g.beginPath(); g.moveTo(-R * 0.86, -R * 0.91); g.lineTo(R * 0.86, R * 0.81); g.stroke();
  g.restore();
}

function bol(g, W, H, t, a, sc) {
  const r = W * 0.2, cx = W * 0.74, cy = H * 0.58;
  g.save(); g.globalAlpha = a; g.translate(cx, cy); g.scale(sc, sc);
  g.fillStyle = 'rgba(0,0,0,0.25)'; g.beginPath(); g.arc(r * 0.04, r * 0.06, r * 1.08, 0, Math.PI * 2); g.fill();
  g.fillStyle = '#FFFFFF'; g.beginPath(); g.arc(0, 0, r * 1.08, 0, Math.PI * 2); g.fill();
  g.strokeStyle = '#F2C94C'; g.lineWidth = r * 0.07; g.stroke();
  g.save(); g.beginPath(); g.arc(0, 0, r, 0, Math.PI * 2); g.clip();
  g.fillStyle = '#F5ECDD'; g.fillRect(-r, -r, 2 * r, 2 * r);
  // bol vu de dessus
  g.fillStyle = '#B3261E'; g.beginPath(); g.arc(0, r * 0.05, r * 0.86, 0, Math.PI * 2); g.fill();
  g.fillStyle = '#D9A14E'; g.beginPath(); g.arc(0, r * 0.05, r * 0.74, 0, Math.PI * 2); g.fill();
  g.strokeStyle = '#F6E2A6'; g.lineWidth = r * 0.035;
  for (let k = -3; k <= 3; k++) { g.beginPath(); g.moveTo(-r * 0.6, r * (0.05 + k * 0.12)); g.bezierCurveTo(-r * 0.2, r * (k * 0.12 - 0.05), r * 0.2, r * (k * 0.12 + 0.15), r * 0.6, r * (0.05 + k * 0.12)); g.stroke(); }
  // tranches de chashu (porc), bien visibles
  [[-0.3, -0.26, -0.3], [0.2, -0.32, 0.25], [0.32, 0.12, 0.1], [-0.22, 0.2, -0.15]].forEach(([x, y, rot]) => {
    g.save(); g.translate(r * x, r * y); g.rotate(rot);
    g.fillStyle = '#8A4A2C'; g.beginPath(); g.ellipse(0, 0, r * 0.27, r * 0.22, 0, 0, Math.PI * 2); g.fill();
    g.fillStyle = '#F2B8A8'; g.beginPath(); g.ellipse(0, 0, r * 0.23, r * 0.18, 0, 0, Math.PI * 2); g.fill();
    g.strokeStyle = '#FFF3EC'; g.lineWidth = r * 0.03; g.beginPath(); g.ellipse(r * 0.02, r * 0.01, r * 0.12, r * 0.08, 0.4, 0.3, 5.6); g.stroke();
    g.restore();
  });
  g.fillStyle = '#FFF8EA'; g.beginPath(); g.ellipse(-r * 0.02, r * 0.52, r * 0.16, r * 0.12, 0, 0, Math.PI * 2); g.fill();
  g.fillStyle = '#F2A13A'; g.beginPath(); g.ellipse(-r * 0.02, r * 0.52, r * 0.08, r * 0.06, 0, 0, Math.PI * 2); g.fill();
  g.restore();
  g.restore();
}

function rond(g, x, y, w, h, r) {
  g.beginPath(); g.moveTo(x + r, y); g.arcTo(x + w, y, x + w, y + h, r); g.arcTo(x + w, y + h, x, y + h, r);
  g.arcTo(x, y + h, x, y, r); g.arcTo(x, y, x + w, y, r); g.closePath();
}

// Téléphone : la carte halal du Premium dans Google Maps (sans logo), le repère le plus proche s'allume.
function telephone(g, W, H, u, a) {
  const pw = W * 0.8, ph = pw * 1.95, x0 = W / 2 - pw / 2, y0 = H * 0.5 - ph / 2 + (1 - a) * H * 0.08;
  g.save(); g.globalAlpha = a;
  g.fillStyle = 'rgba(0,0,0,0.35)'; rond(g, x0 + pw * 0.02, y0 + pw * 0.03, pw, ph, pw * 0.12); g.fill();
  g.fillStyle = '#1C1C1E'; rond(g, x0, y0, pw, ph, pw * 0.12); g.fill();
  const m = pw * 0.035, sx = x0 + m, sy = y0 + m, sw = pw - 2 * m, sh = ph - 2 * m;
  g.save(); rond(g, sx, sy, sw, sh, pw * 0.09); g.clip();
  // carte
  g.fillStyle = '#F1EDE4'; g.fillRect(sx, sy, sw, sh);
  const X = v => sx + v * sw, Y = v => sy + sh * 0.12 + v * sh * 0.8;
  g.fillStyle = '#A9D3EC'; g.beginPath(); g.moveTo(X(0.6), Y(1.1)); g.lineTo(X(0.74), Y(0.76)); g.lineTo(X(1.05), Y(0.64)); g.lineTo(X(1.05), Y(1.1)); g.closePath(); g.fill();
  g.strokeStyle = '#A9D3EC'; g.lineWidth = sw * 0.025; g.beginPath(); g.moveTo(X(0.86), Y(-0.1)); g.bezierCurveTo(X(0.8), Y(0.25), X(0.82), Y(0.5), X(0.75), Y(0.78)); g.stroke();
  g.fillStyle = '#CFE5C2'; [[0.63, 0.28, 0.07, 0.05], [0.25, 0.55, 0.06, 0.07], [0.6, 0.53, 0.06, 0.04]].forEach(([x, y, rx, ry]) => { g.beginPath(); g.ellipse(X(x), Y(y), sw * rx, sw * ry, 0, 0, Math.PI * 2); g.fill(); });
  g.strokeStyle = '#FFFFFF'; g.lineWidth = sw * 0.012;
  [[0, 0.35, 1, 0.42], [0.1, 0, 0.45, 1], [0.5, 0, 0.6, 1], [0, 0.7, 0.7, 0.62]].forEach(([a1, b1, a2, b2]) => { g.beginPath(); g.moveTo(X(a1), Y(b1)); g.lineTo(X(a2), Y(b2)); g.stroke(); });
  const S = { Ikebukuro: [0.3, 0.2], Ueno: [0.66, 0.3], Akihabara: [0.67, 0.42], Tokyo: [0.66, 0.56], Shinagawa: [0.5, 0.86], Shibuya: [0.33, 0.68], Shinjuku: [0.27, 0.45], Asakusa: [0.82, 0.27] };
  const loop = ['Ikebukuro', 'Ueno', 'Akihabara', 'Tokyo', 'Shinagawa', 'Shibuya', 'Shinjuku'];
  g.strokeStyle = '#9ACD32'; g.lineWidth = sw * 0.014; g.beginPath();
  loop.forEach((k, i) => { const [x, y] = S[k]; i ? g.lineTo(X(x), Y(y)) : g.moveTo(X(x), Y(y)); }); g.closePath(); g.stroke();
  g.fillStyle = '#5B5B5B'; g.font = `700 ${sw * 0.038}px Nunito, sans-serif`; g.textAlign = 'center';
  Object.entries(S).forEach(([k, [x, y]]) => g.fillText(k, X(x), Y(y) + sw * 0.07));
  // repères (4 calques de la vraie carte)
  const C = { mosque: '#1F6B45', priere: '#19A5A0', resto: '#E2557B', shop: '#F08A24' };
  const pins = [['mosque', 0.24, 0.62], ['mosque', 0.4, 0.18], ['mosque', 0.8, 0.31], ['mosque', 0.69, 0.33], ['priere', 0.63, 0.58], ['priere', 0.7, 0.62], ['priere', 0.29, 0.42],
    ['resto', 0.65, 0.34], ['resto', 0.68, 0.36], ['resto', 0.62, 0.37], ['resto', 0.71, 0.31], ['resto', 0.79, 0.24], ['resto', 0.25, 0.48], ['resto', 0.3, 0.5], ['resto', 0.64, 0.45], ['resto', 0.56, 0.6], ['resto', 0.33, 0.2], ['resto', 0.45, 0.78],
    ['shop', 0.67, 0.4], ['shop', 0.31, 0.6], ['shop', 0.6, 0.28]];
  const goutte = (x, y, c, k) => { const r = sw * 0.03 * k; g.fillStyle = c; g.strokeStyle = '#FFFFFF'; g.lineWidth = r * 0.25;
    g.beginPath(); g.moveTo(x, y); g.bezierCurveTo(x - r * 1.3, y - r * 1.2, x - r, y - r * 2.6, x, y - r * 2.6); g.bezierCurveTo(x + r, y - r * 2.6, x + r * 1.3, y - r * 1.2, x, y); g.closePath(); g.fill(); g.stroke();
    g.fillStyle = '#FFFFFF'; g.beginPath(); g.arc(x, y - r * 1.75, r * 0.42, 0, Math.PI * 2); g.fill(); };
  pins.forEach(([c, x, y]) => goutte(X(x), Y(y), C[c], 1));
  // point bleu (nous) et le repère halal le plus proche qui s'allume
  const me = [0.345, 0.655], near = [0.385, 0.615];
  g.fillStyle = 'rgba(66,133,244,0.2)'; g.beginPath(); g.arc(X(me[0]), Y(me[1]), sw * 0.06, 0, Math.PI * 2); g.fill();
  g.fillStyle = '#4285F4'; g.strokeStyle = '#fff'; g.lineWidth = sw * 0.008; g.beginPath(); g.arc(X(me[0]), Y(me[1]), sw * 0.022, 0, Math.PI * 2); g.fill(); g.stroke();
  const on = Math.max(0, Math.min(1, (u - 0.7) / 0.4));
  if (on > 0) {
    const pr = (u * 1.6) % 1; g.strokeStyle = `rgba(226,85,123,${(1 - pr) * on})`; g.lineWidth = sw * 0.012;
    g.beginPath(); g.arc(X(near[0]), Y(near[1]) - sw * 0.05, sw * (0.05 + pr * 0.12), 0, Math.PI * 2); g.stroke();
    g.setLineDash([sw * 0.02, sw * 0.015]); g.strokeStyle = `rgba(66,133,244,${on})`; g.lineWidth = sw * 0.01;
    g.beginPath(); g.moveTo(X(me[0]), Y(me[1])); g.lineTo(X(near[0]), Y(near[1])); g.stroke(); g.setLineDash([]);
  }
  goutte(X(near[0]), Y(near[1]), '#E2557B', 1 + on * 0.9);
  if (on > 0) {
    const bw = sw * 0.62, bh = sw * 0.16, bx = X(near[0]) - bw * 0.1, by = Y(near[1]) - sw * 0.36;
    g.globalAlpha = a * on; g.fillStyle = '#FFFFFF'; g.shadowColor = 'rgba(0,0,0,0.25)'; g.shadowBlur = sw * 0.03; rond(g, bx, by, bw, bh, bh * 0.25); g.fill(); g.shadowBlur = 0;
    g.fillStyle = '#E2557B'; g.font = `900 ${bh * 0.34}px Nunito, sans-serif`; g.textAlign = 'left'; g.fillText('Halal ramen', bx + bh * 0.25, by + bh * 0.45);
    g.fillStyle = '#5B5B5B'; g.font = `700 ${bh * 0.26}px Nunito, sans-serif`; g.fillText('4 min walk', bx + bh * 0.25, by + bh * 0.8);
    g.globalAlpha = a;
  }
  // barre du haut : nom de la carte et calques
  g.fillStyle = '#FFFFFF'; g.shadowColor = 'rgba(0,0,0,0.18)'; g.shadowBlur = sw * 0.03; rond(g, sx + sw * 0.05, sy + sh * 0.035, sw * 0.9, sh * 0.06, sh * 0.03); g.fill(); g.shadowBlur = 0;
  g.fillStyle = '#1F2A24'; g.font = `800 ${sw * 0.05}px Nunito, sans-serif`; g.textAlign = 'left'; g.fillText('Salam Tokyo Halal Map', sx + sw * 0.1, sy + sh * 0.075);
  const L = [['Mosques', C.mosque], ['Prayer rooms', C.priere], ['Halal food', C.resto], ['Shops', C.shop]];
  let cx = sx + sw * 0.05; g.font = `800 ${sw * 0.034}px Nunito, sans-serif`;
  L.forEach(([t, c]) => { const w = g.measureText(t).width + sw * 0.06; g.fillStyle = c; rond(g, cx, sy + sh * 0.105, w, sh * 0.035, sh * 0.017); g.fill(); g.fillStyle = '#fff'; g.fillText(t, cx + sw * 0.03, sy + sh * 0.128); cx += w + sw * 0.015; });
  g.restore();
  g.fillStyle = '#1C1C1E'; rond(g, W / 2 - pw * 0.15, sy + pw * 0.02, pw * 0.3, pw * 0.06, pw * 0.03); g.fill();
  g.restore();
}
