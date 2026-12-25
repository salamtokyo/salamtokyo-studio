export default ({ g, t, W, H, scene, plan, u }) => {
  if (scene !== 0) return;

  const mid = W * 0.5;
  const splitW = 14;
  const pad = 0;

  g.save();
  g.beginPath();
  g.rect(mid, 0, W - mid, H);
  g.clip();

  const sky = g.createLinearGradient(0, 0, 0, H);
  sky.addColorStop(0, '#bfe6f7');
  sky.addColorStop(0.45, '#eaf7fb');
  sky.addColorStop(0.46, '#b9dca8');
  sky.addColorStop(1, '#86b96f');
  g.fillStyle = sky;
  g.fillRect(mid, 0, W - mid, H);

  const sun = g.createRadialGradient(W * 0.78, H * 0.18, 10, W * 0.78, H * 0.18, 180);
  sun.addColorStop(0, 'rgba(255,250,210,0.95)');
  sun.addColorStop(1, 'rgba(255,250,210,0)');
  g.fillStyle = sun;
  g.fillRect(mid, 0, W - mid, H);

  g.fillStyle = '#9fcf93';
  g.beginPath();
  g.moveTo(mid, H * 0.48);
  g.quadraticCurveTo(W * 0.62, H * 0.40, W * 0.75, H * 0.46);
  g.quadraticCurveTo(W * 0.88, H * 0.39, W, H * 0.45);
  g.lineTo(W, H * 0.55);
  g.lineTo(mid, H * 0.55);
  g.closePath();
  g.fill();

  g.fillStyle = '#7fbe6a';
  g.fillRect(mid, H * 0.46, W - mid, H * 0.54);
  for (let i = 0; i < 120; i++) {
    const x = mid + 10 + ((i * 73) % (W - mid - 20));
    const y = H * 0.48 + ((i * 41) % (H * 0.5));
    g.strokeStyle = i % 2 ? '#6aa85a' : '#93c97a';
    g.lineWidth = 2;
    g.beginPath();
    g.moveTo(x, y);
    g.quadraticCurveTo(x - 3, y - 10, x + (i % 3 - 1) * 4, y - 18 - (i % 5) * 2);
    g.stroke();
  }

  const tree = (tx, ty, sc) => {
    g.save();
    g.translate(tx, ty);
    g.scale(sc, sc);
    g.fillStyle = '#7a523f';
    g.beginPath();
    g.moveTo(-18, 0);
    g.quadraticCurveTo(-10, -120, -30, -220);
    g.lineTo(10, -220);
    g.quadraticCurveTo(20, -120, 22, 0);
    g.closePath();
    g.fill();
    g.strokeStyle = '#7a523f';
    g.lineWidth = 10;
    g.lineCap = 'round';
    const branch = (x1, y1, x2, y2, x3, y3) => { g.beginPath(); g.moveTo(x1, y1); g.quadraticCurveTo(x2, y2, x3, y3); g.stroke(); };
    branch(-5, -160, -80, -210, -140, -200);
    branch(0, -180, 70, -240, 140, -230);
    branch(0, -130, 60, -150, 120, -140);
    const blobs = [
      [-140,-210,70],[-80,-230,65],[0,-250,80],[80,-245,70],[140,-225,68],
      [-100,-170,55],[100,-170,55],[0,-180,60],[-40,-210,50],[50,-210,55]
    ];
    blobs.forEach((b, i) => {
      const r = b[2];
      const grad = g.createRadialGradient(b[0], b[1], r * 0.2, b[0], b[1], r);
      grad.addColorStop(0, '#fde8ef');
      grad.addColorStop(1, i % 2 ? '#f6bfd3' : '#f9cfdd');
      g.fillStyle = grad;
      g.beginPath();
      g.arc(b[0], b[1], r, 0, Math.PI * 2);
      g.fill();
    });
    for (let i = 0; i < 40; i++) {
      const bx = -150 + ((i * 37) % 300);
      const by = -260 + ((i * 23) % 120);
      g.fillStyle = i % 3 === 0 ? '#fff2f6' : '#f7c3d6';
      g.beginPath();
      g.arc(bx, by, 5 + (i % 4) * 2, 0, Math.PI * 2);
      g.fill();
    }
    g.restore();
  };
  tree(W * 0.78, H * 0.62, 1.15);
  tree(W * 0.58, H * 0.50, 0.55);

  g.fillStyle = 'rgba(0,0,0,0.10)';
  g.beginPath();
  g.ellipse(W * 0.75, H * 0.74, 190, 45, 0, 0, Math.PI * 2);
  g.fill();

  const blanketY = H * 0.67;
  const blanketW = 360;
  const blanketH = 150;
  const bx = W * 0.75 - blanketW / 2;
  const by = blanketY;
  g.save();
  g.translate(W * 0.75, by + blanketH / 2);
  g.scale(1, 0.55);
  g.fillStyle = '#f7efe2';
  g.beginPath();
  g.roundRect(-blanketW / 2, -blanketH / 2, blanketW, blanketH, 18);
  g.fill();
  g.fillStyle = 'rgba(214, 90, 90, 0.28)';
  const cell = 36;
  for (let ix = -blanketW / 2; ix < blanketW / 2; ix += cell) {
    for (let iy = -blanketH / 2; iy < blanketH / 2; iy += cell) {
      if (((Math.floor((ix + blanketW / 2) / cell) + Math.floor((iy + blanketH / 2) / cell)) % 2) === 0) {
        g.fillRect(ix, iy, cell, cell);
      }
    }
  }
  g.strokeStyle = '#e8d8c6';
  g.lineWidth = 4;
  g.beginPath();
  g.roundRect(-blanketW / 2, -blanketH / 2, blanketW, blanketH, 18);
  g.stroke();
  g.restore();

  g.fillStyle = '#c48a52';
  g.beginPath();
  g.ellipse(W * 0.75, H * 0.715, 34, 14, 0, 0, Math.PI * 2);
  g.fill();
  g.fillStyle = '#e7c89a';
  g.fillRect(W * 0.75 - 30, H * 0.695, 60, 20);
  g.strokeStyle = '#a86a3a';
  g.lineWidth = 3;
  g.beginPath();
  g.arc(W * 0.75, H * 0.695, 26, Math.PI, 0);
  g.stroke();
  g.fillStyle = '#fffaf0';
  g.beginPath(); g.arc(W * 0.70, H * 0.708, 10, 0, Math.PI * 2); g.fill();
  g.fillStyle = '#2f6b4f'; g.fillRect(W * 0.697, H * 0.702, 7, 12);
  g.fillStyle = '#ffb36b';
  g.beginPath(); g.arc(W * 0.80, H * 0.706, 9, 0, Math.PI * 2); g.fill();
  g.fillStyle = '#ffd86a';
  g.beginPath(); g.arc(W * 0.815, H * 0.712, 8, 0, Math.PI * 2); g.fill();

  const drawPerson = (cx, cy, opts) => {
    const bob = Math.sin(t * 1.2 + (opts.phase || 0)) * 2;
    g.save();
    g.translate(cx, cy + bob);

    g.fillStyle = 'rgba(0,0,0,0.10)';
    g.beginPath(); g.ellipse(0, 86, 42, 10, 0, 0, Math.PI * 2); g.fill();

    g.strokeStyle = opts.pants;
    g.lineWidth = 16;
    g.lineCap = 'round';
    g.beginPath(); g.moveTo(-12, 40); g.quadraticCurveTo(-28, 68, -40, 78); g.stroke();
    g.beginPath(); g.moveTo(12, 40); g.quadraticCurveTo(28, 68, 42, 76); g.stroke();
    g.fillStyle = opts.shoe || '#f4f1ea';
    g.beginPath(); g.ellipse(-42, 82, 12, 7, -0.2, 0, Math.PI*2); g.fill();
    g.beginPath(); g.ellipse(44, 80, 12, 7, 0.2, 0, Math.PI*2); g.fill();

    g.fillStyle = opts.top;
    if (opts.robe) {
      g.beginPath();
      g.moveTo(-28, -10);
      g.quadraticCurveTo(-42, 30, -38, 62);
      g.lineTo(38, 62);
      g.quadraticCurveTo(42, 30, 28, -10);
      g.closePath();
      g.fill();
    } else {
      g.beginPath();
      g.roundRect(-26, -10, 52, 58, 14);
      g.fill();
      g.fillStyle = opts.inner || '#fff';
      g.beginPath(); g.moveTo(-8,-10); g.lineTo(0,8); g.lineTo(8,-10); g.closePath(); g.fill();
    }

    g.strokeStyle = opts.top;
    g.lineWidth = 13;
    g.beginPath(); g.moveTo(-24, 2); g.quadraticCurveTo(-48, 28, -34, 46); g.stroke();
    g.beginPath(); g.moveTo(24, 2); g.quadraticCurveTo(46, 30, 36, 46); g.stroke();
    g.fillStyle = opts.skin;
    g.beginPath(); g.arc(-34, 48, 7, 0, Math.PI * 2); g.fill();
    g.beginPath(); g.arc(36, 48, 7, 0, Math.PI * 2); g.fill();

    g.fillStyle = opts.skin;
    g.fillRect(-8, -24, 16, 18);

    g.fillStyle = opts.skin;
    g.beginPath();
    g.ellipse(0, -48, 28, 32, 0, 0, Math.PI * 2);
    g.fill();

    if (opts.hijab) {
      g.fillStyle = opts.hijab;
      g.beginPath();
      g.ellipse(0, -52, 33, 36, 0, 0, Math.PI * 2);
      g.fill();
      g.fillStyle = opts.skin;
      g.beginPath();
      g.ellipse(0, -44, 22, 24, 0, 0, Math.PI * 2);
      g.fill();
      g.strokeStyle = opts.hijab;
      g.lineWidth = 4;
      g.beginPath();
      g.ellipse(0, -44, 23, 25, 0, Math.PI * 1.05, Math.PI * 1.95);
      g.stroke();
      g.fillStyle = opts.hijab;
      g.beginPath();
      g.moveTo(-28, -30);
      g.quadraticCurveTo(-40, 10, -30, 50);
      g.lineTo(30, 50);
      g.quadraticCurveTo(40, 10, 28, -30);
      g.quadraticCurveTo(0, -10, -28, -30);
      g.fill();
    } else {
      g.fillStyle = opts.hair;
      g.beginPath();
      g.ellipse(0, -58, 30, 22, 0, Math.PI, 0);
      g.quadraticCurveTo(30, -40, 24, -28);
      g.quadraticCurveTo(0, -36, -24, -28);
      g.quadraticCurveTo(-30, -40, -30, -58);
      g.fill();
    }

    const blink = (Math.sin(t * 0.9 + (opts.phase || 0)) > 0.97) ? 0.1 : 1;
    g.fillStyle = '#3a2a22';
    g.beginPath(); g.ellipse(-9, -48, 2.6, 3.2 * blink, 0, 0, Math.PI * 2); g.fill();
    g.beginPath(); g.ellipse(9, -48, 2.6, 3.2 * blink, 0, 0, Math.PI * 2); g.fill();
    g.fillStyle = 'rgba(255,150,150,0.35)';
    g.beginPath(); g.ellipse(-16, -40, 5, 3, 0, 0, Math.PI*2); g.fill();
    g.beginPath(); g.ellipse(16, -40, 5, 3, 0, 0, Math.PI*2); g.fill();
    g.strokeStyle = '#7a4a3a';
    g.lineWidth = 2.2;
    g.beginPath();
    g.arc(0, -40, 7, 0.15 * Math.PI, 0.85 * Math.PI);
    g.stroke();

    if (!opts.hijab) {
      g.strokeStyle = opts.hair;
      g.lineWidth = 1.8;
      g.beginPath(); g.moveTo(-14,-56); g.quadraticCurveTo(-9,-59,-4,-56); g.stroke();
      g.beginPath(); g.moveTo(4,-56); g.quadraticCurveTo(9,-59,14,-56); g.stroke();
    }

    g.restore();
  };

  drawPerson(W * 0.69, H * 0.61, {
    skin: '#B07C54', hair: '#1E1A17', top: '#3E7D5E', inner: '#FFFFFF', pants: '#2B2F3A', shoe: '#F4F1EA', phase: 0
  });
  drawPerson(W * 0.81, H * 0.60, {
    skin: '#DBA27C', hijab: '#E8A0B4', top: '#F4E3D7', pants: '#3A3A48', robe: true, phase: 1.2
  });

  for (let i = 0; i < 28; i++) {
    const px = mid + ((i * 97 + t * 18 * (0.4 + (i % 5) * 0.1)) % (W - mid));
    const py = ((i * 71 + t * 55 * (0.5 + (i % 4) * 0.12)) % (H + 40)) - 20;
    const rot = t * (0.6 + (i % 3) * 0.3) + i;
    g.save();
    g.translate(px, py);
    g.rotate(rot);
    g.fillStyle = i % 2 ? 'rgba(247,185,201,0.85)' : 'rgba(252,220,228,0.85)';
    g.beginPath();
    g.ellipse(0, 0, 9, 5, 0, 0, Math.PI * 2);
    g.fill();
    g.restore();
  }

  g.save();
  g.font = '700 28px "Fredoka", sans-serif';
  g.fillStyle = 'rgba(255,255,255,0.92)';
  g.textAlign = 'center';
  g.fillText('calm hanami', W * 0.75, H * 0.86);
  g.restore();

  g.restore();

  g.save();
  g.beginPath();
  g.rect(0, 0, mid, H);
  g.clip();
  g.fillStyle = 'rgba(255, 210, 140, 0.06)';
  g.fillRect(0, 0, mid, H);
  const partyGoer = (px, py, sc, col, raise) => {
    g.save(); g.translate(px, py); g.scale(sc, sc);
    g.fillStyle = 'rgba(0,0,0,0.12)';
    g.beginPath(); g.ellipse(0, 86, 30, 7, 0, 0, Math.PI*2); g.fill();
    g.fillStyle = col;
    g.beginPath(); g.roundRect(-18,-5,36,50,10); g.fill();
    g.strokeStyle = '#3a3a44'; g.lineWidth=10; g.lineCap='round';
    g.beginPath(); g.moveTo(-8,42); g.lineTo(-10,78); g.stroke();
    g.beginPath(); g.moveTo(8,42); g.lineTo(10,78); g.stroke();
    g.fillStyle = '#E8C29A';
    g.beginPath(); g.arc(0,-28,18,0,Math.PI*2); g.fill();
    g.fillStyle = '#2a221c';
    g.beginPath(); g.arc(0,-32,18,Math.PI,0); g.quadraticCurveTo(18,-20,14,-16); g.quadraticCurveTo(0,-22,-14,-16); g.quadraticCurveTo(-18,-20,-18,-32); g.fill();
    g.strokeStyle = col; g.lineWidth=9;
    if (raise) {
      g.beginPath(); g.moveTo(16,-2); g.quadraticCurveTo(34,-20,28,-42); g.stroke();
      g.beginPath(); g.moveTo(-16,2); g.quadraticCurveTo(-30,18,-22,36); g.stroke();
      g.fillStyle = '#f6e7a8';
      g.fillRect(24,-52,10,16);
      g.fillStyle = '#fff';
      g.fillRect(24,-55,10,4);
    } else {
      g.beginPath(); g.moveTo(16,2); g.quadraticCurveTo(32,20,24,36); g.stroke();
      g.beginPath(); g.moveTo(-16,2); g.quadraticCurveTo(-30,18,-22,36); g.stroke();
    }
    g.fillStyle = '#E8C29A';
    if (raise) { g.beginPath(); g.arc(28,-44,5,0,Math.PI*2); g.fill(); }
    g.restore();
  };
  partyGoer(mid * 0.18, H * 0.52, 0.72, '#6b7db3', true);
  partyGoer(mid * 0.38, H * 0.54, 0.68, '#d47a7a', true);
  partyGoer(mid * 0.82, H * 0.53, 0.70, '#7aa87a', false);
  partyGoer(mid * 0.58, H * 0.56, 0.60, '#c9a06a', true);

  for (let i = 0; i < 18; i++) {
    const px = ((i * 53 + t * 30 * (0.3 + (i % 3) * 0.2)) % mid);
    const py = ((i * 89 + t * 70 * (0.4 + (i % 4) * 0.1)) % H);
    g.save();
    g.translate(px, py);
    g.rotate(t * 2 + i);
    g.fillStyle = ['rgba(242,201,76,0.7)', 'rgba(232,160,180,0.7)', 'rgba(255,255,255,0.6)'][i % 3];
    g.fillRect(-6, -3, 12, 6);
    g.restore();
  }
  g.font = '700 28px "Fredoka", sans-serif';
  g.fillStyle = 'rgba(255,255,255,0.92)';
  g.textAlign = 'center';
  g.fillText('hanami party', mid * 0.5, H * 0.86);
  g.restore();

  const grad = g.createLinearGradient(mid - 18, 0, mid + 18, 0);
  grad.addColorStop(0, 'rgba(0,0,0,0)');
  grad.addColorStop(0.5, 'rgba(0,0,0,0.25)');
  grad.addColorStop(1, 'rgba(0,0,0,0)');
  g.fillStyle = grad;
  g.fillRect(mid - 18, 0, 36, H);

  g.fillStyle = 'rgba(255,255,255,0.95)';
  g.fillRect(mid - splitW / 2, 0, splitW, H);
  g.fillStyle = 'rgba(247, 201, 214, 0.9)';
  g.fillRect(mid - 2, 0, 4, H);

  const badge = (text, x, color) => {
    g.save();
    g.font = '800 26px "Nunito", sans-serif';
    const tw = g.measureText(text).width;
    const bw = tw + 36;
    const bh = 46;
    const y = H * 0.12;
    g.fillStyle = 'rgba(31,42,36,0.55)';
    g.beginPath(); g.roundRect(x - bw / 2 + 3, y - bh / 2 + 3, bw, bh, 23); g.fill();
    g.fillStyle = color;
    g.beginPath(); g.roundRect(x - bw / 2, y - bh / 2, bw, bh, 23); g.fill();
    g.fillStyle = '#fff';
    g.textAlign = 'center';
    g.textBaseline = 'middle';
    g.fillText(text, x, y + 1);
    g.restore();
  };
  badge('BEFORE', mid * 0.5, 'rgba(214, 120, 80, 0.92)');
  badge('AFTER', mid + (W - mid) * 0.5, 'rgba(90, 160, 110, 0.92)');

  g.save();
  g.font = '700 22px "Nunito", sans-serif';
  g.fillStyle = 'rgba(255,255,255,0.95)';
  g.textAlign = 'center';
  g.textBaseline = 'middle';
  g.fillStyle = 'rgba(31,42,36,0.55)';
  g.beginPath(); g.arc(mid, H * 0.12, 26, 0, Math.PI * 2); g.fill();
  g.fillStyle = '#F7D2A8';
  g.beginPath(); g.arc(mid, H * 0.12, 23, 0, Math.PI * 2); g.fill();
  g.fillStyle = '#4a3a2e';
  g.font = '900 20px "Nunito", sans-serif';
  g.fillText('VS', mid, H * 0.12 + 1);
  g.restore();
};
