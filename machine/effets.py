"""Fabrique projets/<id>/effets.js à partir d'une petite description (règles de la bible du 28/12) :
- le guide feuilleté sur le téléphone d'Amira (couverture → quelques pages → la bonne page, qui s'agrandit) ;
- une mini Amira qui se déplace à l'écran et montre ce qu'il faut regarder (ou salue) ;
- la bulle « Comment HALAL » avec la flèche vers les commentaires, et la Halal Card affichée pendant la phrase.

python machine/effets.py <id> <spec.json>
spec = {
 "telephone": {"plans": [p_debut, p_fin], "debut": 0.4, "pages": ["p13", "p26"], "cible": "p30", "titre": "SALAM TOKYO GUIDE · PAGE 30"},
 "mini": [{"plan": 9, "pose": "pointe_gauche", "de": [0.85, 0.80], "a": [0.80, 0.62], "taille": 0.22}, ...],
 "fleche": [plan, ...], "carte": [plan, ...]
}
Les numéros de plan sont comptés sur tout le film."""
import base64, io, json, pathlib, sys
from PIL import Image
ROOT = pathlib.Path(__file__).resolve().parents[1]

def data(path, largeur=None, fmt='JPEG'):
    im = Image.open(path)
    if largeur and im.width > largeur: im = im.resize((largeur, round(im.height * largeur / im.width)), Image.LANCZOS)
    b = io.BytesIO()
    if fmt == 'PNG': im.save(b, 'PNG')
    else: im.convert('RGB').save(b, 'JPEG', quality=86)
    return f"data:image/{'png' if fmt == 'PNG' else 'jpeg'};base64," + base64.b64encode(b.getvalue()).decode()

JS = r"""
const E = x => { x = Math.max(0, Math.min(1, x)); return x * x * (3 - 2 * x); };
const charge = async src => { const i = new Image(); i.src = src; await i.decode(); return i; };
const SPEC = __SPEC__;
const IMG = {}; for (const [k, v] of Object.entries(__IMG__)) IMG[k] = await charge(v);
function rond(g, x, y, w, h, r) { g.beginPath(); g.moveTo(x + r, y); g.arcTo(x + w, y, x + w, y + h, r); g.arcTo(x + w, y + h, x, y + h, r); g.arcTo(x, y + h, x, y, r); g.arcTo(x, y, x + w, y, r); g.closePath(); }

// le guide sur le téléphone : couverture, on feuillette, la bonne page s'agrandit
function telephone(g, W, H, k, u) {
  const T = SPEC.telephone; if (!T || k < T.plans[0] || k > T.plans[1]) return;
  const t = k === T.plans[0] ? u - T.debut : 99;            // temps depuis que le téléphone sort
  if (t < 0) return;
  const seq = ['cover', ...T.pages, T.cible], d0 = 0.7, dp = 0.32, tCible = d0 + dp * (seq.length - 2), tZoom = tCible + 0.55;
  const sortie = E(t / 0.3);
  let zoom = E((t - tZoom) / 0.45);
  if (k === T.plans[1] && T.plans[1] !== T.plans[0] && T.fin) zoom *= 1 - E((u - T.fin) / 0.35);
  const pw = W * 0.62, ph = pw * 2.02, x0 = W / 2 - pw / 2, y0 = H * 0.52 - ph / 2 + (1 - sortie) * H * 0.5;
  g.save();
  g.globalAlpha = 1 - zoom * 0.999;
  g.fillStyle = 'rgba(0,0,0,0.3)'; rond(g, x0 + pw * 0.03, y0 + pw * 0.04, pw, ph, pw * 0.12); g.fill();
  g.fillStyle = '#1C1C1E'; rond(g, x0, y0, pw, ph, pw * 0.12); g.fill();
  const m = pw * 0.04, sx = x0 + m, sy = y0 + m * 2.2, sw = pw - 2 * m, sh = ph - m * 4.4;
  g.save(); rond(g, sx, sy, sw, sh, pw * 0.05); g.clip(); g.fillStyle = '#FBF6EE'; g.fillRect(sx, sy, sw, sh);
  // quelle page : couverture puis défilement
  let i = t < d0 ? 0 : Math.min(seq.length - 1, 1 + Math.floor((t - d0) / dp)), f = t < d0 ? 0 : ((t - d0) / dp) % 1;
  if (i >= seq.length - 1) f = 0;
  const draw = (n, off) => { const im = IMG[n]; const w = sw, h = w * im.height / im.width; g.drawImage(im, sx + off, sy + (sh - h) / 2, w, h); };
  if (f > 0.55 && i < seq.length - 1) { const s = E((f - 0.55) / 0.45); draw(seq[i], -s * sw); draw(seq[i + 1], (1 - s) * sw); }
  else draw(seq[i], 0);
  g.restore();
  g.fillStyle = '#1C1C1E'; rond(g, W / 2 - pw * 0.14, y0 + pw * 0.035, pw * 0.28, pw * 0.05, pw * 0.025); g.fill();
  g.restore();
  if (zoom > 0.01) {                                        // la page sort du téléphone et s'agrandit
    const im = IMG[T.cible], w = W * (0.62 + 0.22 * zoom), h = w * im.height / im.width, x = (W - w) / 2, y = H * 0.55 - h / 2;
    g.save(); g.globalAlpha = zoom; g.fillStyle = 'rgba(15,20,18,0.55)'; g.fillRect(0, 0, W, H);
    g.fillStyle = '#FBF6EE'; g.font = `900 ${W * 0.04}px Nunito, sans-serif`; g.textAlign = 'center'; g.fillText(T.titre, W / 2, y - W * 0.035);
    g.shadowColor = 'rgba(0,0,0,0.35)'; g.shadowBlur = W * 0.03; g.drawImage(im, x, y, w, h); g.restore();
  }
}
// mini Amira façon animé : tête, buste et petite main, sans fond ; elle parle (bouche) et montre ce qu'elle explique
function mini(g, W, H, k, u, t) {
  for (const M of SPEC.mini || []) {
    if (M.plan !== k) continue;
    const a = E(u / 0.25) * (M.jusqu ? 1 - E((u - M.jusqu) / 0.25) : 1), mv = E((u - (M.depuis || 0.15)) / 0.5);
    const parle = M.parle !== false && Math.floor(t * 8.5) % 2 === 0, im = IMG['mini_' + M.pose + (parle ? '_b' : '')] || IMG['mini_' + M.pose];
    const x = W * (M.de[0] + (M.a[0] - M.de[0]) * mv), y = H * (M.de[1] + (M.a[1] - M.de[1]) * mv) + Math.sin(t * 5) * H * 0.003;
    const h = H * (M.taille || 0.16), w = h * im.width / im.height, pop = 0.8 + 0.2 * E(u / 0.3);
    g.save(); g.globalAlpha = a; g.translate(x, y); g.scale(pop * (M.miroir ? -1 : 1), pop);
    g.shadowColor = 'rgba(0,0,0,0.45)'; g.shadowBlur = W * 0.02; g.shadowOffsetY = W * 0.006;
    g.drawImage(im, -w / 2, -h, w, h); g.restore();
  }
}
function fleche(g, W, H, t, a) {
  const y = H * 0.83 + Math.sin(t * 7) * H * 0.012, x = W * 0.5;
  g.save(); g.globalAlpha = a;
  g.fillStyle = '#2F6B4F'; rond(g, x - W * 0.33, y - H * 0.075, W * 0.66, H * 0.05, H * 0.025); g.fill();
  g.fillStyle = '#FFFFFF'; g.font = `900 ${W * 0.045}px Nunito, sans-serif`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('Comment HALAL', x + W * 0.035, y - H * 0.05);
  const bx = x - W * 0.25, by = y - H * 0.05;              // petite bulle dessinée (pas d'emoji)
  g.fillStyle = '#FFFFFF'; rond(g, bx - W * 0.035, by - W * 0.026, W * 0.07, W * 0.048, W * 0.014); g.fill();
  g.beginPath(); g.moveTo(bx - W * 0.016, by + W * 0.02); g.lineTo(bx - W * 0.026, by + W * 0.038); g.lineTo(bx + W * 0.002, by + W * 0.02); g.fill();
  g.fillStyle = '#2F6B4F'; for (const d of [-1, 0, 1]) { g.beginPath(); g.arc(bx + d * W * 0.017, by - W * 0.002, W * 0.006, 0, 7); g.fill(); }
  g.fillStyle = '#F2C94C'; g.strokeStyle = '#1F2A24'; g.lineWidth = W * 0.008;
  g.beginPath(); g.moveTo(x - W * 0.07, y); g.lineTo(x + W * 0.07, y); g.lineTo(x, y + H * 0.06); g.closePath(); g.fill(); g.stroke();
  g.restore();
}
function carte(g, W, H, a) {                                // la Halal Card pendant la phrase, en haut à droite
  const im = IMG.carte, h = H * 0.36, w = h * im.width / im.height, x = W * 0.94 - w, y = H * 0.17;
  g.save(); g.globalAlpha = a; g.translate(x + w / 2, y + h / 2); g.rotate(0.05 * (1 - a)); g.scale(0.85 + 0.15 * a, 0.85 + 0.15 * a);
  g.shadowColor = 'rgba(0,0,0,0.35)'; g.shadowBlur = W * 0.03; g.drawImage(im, -w / 2, -h / 2, w, h); g.restore();
}
export default ({g, t, W, H, scene, plan, u}) => {
  telephone(g, W, H, plan, u);
  if ((SPEC.carte || []).includes(plan)) carte(g, W, H, E((u - 0.3) / 0.35));
  if ((SPEC.fleche || []).includes(plan)) fleche(g, W, H, t, E(u / 0.3));
  mini(g, W, H, plan, u, t);
};
"""

def main(eid, spec_path):
    spec = json.loads(pathlib.Path(spec_path).read_text())
    img = {}
    T = spec.get('telephone')
    if T:
        for n in ['cover', *T['pages'], T['cible']]: img[n] = data(ROOT / f'machine/guide/{n}.png', 720)
    if spec.get('carte'): img['carte'] = data(ROOT / 'machine/guide/halalcard.png', 540)
    for M in spec.get('mini', []):
        img['mini_' + M['pose']] = data(ROOT / f"machine/mini/{M['pose']}.png", 360, 'PNG')
        if (ROOT / f"machine/mini/{M['pose']}_b.png").exists(): img['mini_' + M['pose'] + '_b'] = data(ROOT / f"machine/mini/{M['pose']}_b.png", 360, 'PNG')
    js = f"// {eid} : effets générés par machine/effets.py (téléphone, mini Amira, bulle, Halal Card).\n" + \
         JS.replace('__SPEC__', json.dumps(spec)).replace('__IMG__', json.dumps(img))
    (ROOT / f'projets/{eid}/effets.js').write_text(js)
    print(eid, 'effets.js', round(len(js) / 1024), 'Ko')

if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
