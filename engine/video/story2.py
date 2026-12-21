"""Salam Tokyo story-format 2D engine (rebuilt 16/12).
Episode data: eps2.py -> EPS[key]. Usage: python3 story2.py <key>  -> <name>.html + <name>_times.json
Page 540x960 CSS px, rendered at 2x (1080x1920) by render.py (window.render(t))."""
import sys, json, base64
sys.path.insert(0, "/home/claude/video"); sys.path.insert(0, "/home/claude/gen")
from rig import yusuf_rig, amira_rig
from troupe import obaachan, kenji, tanaka

V = "/home/claude/video"
FS = f"{V}/node_modules/@fontsource"
JP = "'Noto Sans CJK JP','Noto Sans JP',sans-serif"

# ---------------------------------------------------------------- poses
# [up, head, armL, foreL, armR, foreR] in degrees, pivots at shoulders / elbows (rig coords)
POSES = {
    'idle':    [0, 0, 8, 0, -8, 0],
    'worried': [0, -4, 18, 95, -18, -95],
    'shock':   [-2, -3, 140, 20, -140, -20],
    'confused': [0, 6, 8, 0, -30, -120],
    'happy':   [0, 3, 10, 0, -20, -40],
    'point':   [0, 2, 8, 0, -125, -15],
    'read':    [0, 4, 12, -118, -10, 0],
    'readpt':  [0, 4, 12, -118, -120, -15],
    'eat':     [0, 3, 8, 0, 25, 135],
    'shrug':   [0, 5, 30, 110, -30, -110],
    'cheer':   [0, -3, 150, 10, -150, -10],
}
PIV = {'y': dict(up=(100, 262), head=(100, 128), armL=(51, 150), foreL=(51, 198), armR=(149, 150), foreR=(149, 198)),
       'a': dict(up=(100, 262), head=(100, 132), armL=(52, 160), foreL=(52, 210), armR=(148, 160), foreR=(148, 210))}
FACES = {'y': ['happy', 'confused', 'worried', 'shock'], 'a': ['happy', 'stern', 'aha', 'smug']}

BOOK = ('<g transform="translate(30 236) rotate(-6)"><rect width="44" height="60" rx="3" fill="#EAF2EC" stroke="#FFF" stroke-width="1.5"/>'
        '<rect x="6" y="6" width="26" height="4" rx="2" fill="#2F6B4F"/>'
        '<text x="6" y="22" font-family="Fredoka" font-weight="700" font-size="10" fill="#1F2A24">Salam</text>'
        '<text x="6" y="32" font-family="Fredoka" font-weight="700" font-size="10" fill="#1F2A24">Tokyo</text>'
        '<path d="M22 54 L24 38 L26 54 Z" fill="#E8A0B4"/><rect x="0" y="54" width="44" height="6" fill="#2F6B4F"/></g>')


def font_css(http=False):
    css = ""
    base = "/video/node_modules/@fontsource" if http else f"file://{FS}"
    for fam, d, ws, subs in [("Fredoka", "fredoka", [500, 600, 700], ["latin"]), ("Nunito", "nunito", [600, 700, 800, 900], ["latin"]),
                             ("PlexAr", "ibm-plex-sans-arabic", [600], ["arabic", "latin"])]:
        for w in ws:
            for sub in subs:
                css += f"@font-face{{font-family:'{fam}';font-weight:{w};src:url({base}/{d}/files/{d}-{sub}-{w}-normal.woff2)}}\n"
    return css


def rig_with_items(fn, p, item, holder):
    s = fn(p)
    a = s.index(f'<g id="{p}Item">')
    # replace the whole item group content (balanced <g> count)
    depth, i = 0, a
    while True:
        o = s.find('<g', i); c = s.find('</g>', i)
        if o != -1 and o < c: depth += 1; i = o + 2
        else:
            depth -= 1; i = c + 4
            if depth == 0: break
    return s[:a] + f'<g id="{p}Item">{item}</g>' + s[i:]


def page_html(pid, chap, title, body, chips):
    body = body.replace('[[', '<span style="background:linear-gradient(transparent 55%,#F2C94C 55%)">').replace(']]', '</span>')
    ch = ('<div style="display:flex;flex-wrap:wrap;gap:6px;margin-top:9px">' + "".join(f'<span style="font:800 14px Nunito;background:#E3EFE6;color:#2F6B4F;border-radius:999px;padding:4px 10px">{c}</span>' for c in chips) + '</div>') if chips else ''
    return (f'<div id="{pid}" class="abs" style="z-index:30;left:34px;right:34px;top:372px;opacity:0;background:#FBF6EE;border-radius:10px;box-shadow:0 18px 40px rgba(0,0,0,.28);overflow:hidden;transform-origin:70% 100%">'
            f'<div style="margin:12px 18px 0;padding-bottom:6px;border-bottom:1px solid #E3D2BD;display:flex;justify-content:space-between;font:800 11px Nunito;letter-spacing:.12em;color:#7A857E"><span>SALAM TOKYO</span><span>{chap}</span></div>'
            f'<div style="padding:8px 18px 14px"><div style="font:700 30px/1.08 Fredoka;color:#2F6B4F">{title}</div>'
            f'<div style="font:700 19px/1.38 Nunito;color:#1F2A24;margin-top:6px">{body}</div>{ch}</div></div>')


def build(E):
    M = json.load(open(E['voice'] + '/meta.json')); D, D10 = M['D'], M['D10']
    W = {int(k): v for k, v in M['W'].items()}
    L = []; t = 0.4
    for d in D: L.append(round(t, 2)); t += d + 0.15
    END = round(L[-1] + D[-1] + 0.25, 2); CTA = round(END + 0.45, 2); DUR = round(CTA + D10 + 1.2, 2)
    GET = E['get']
    txt = E['txt']
    # subtitle schedule (split parts, hidden while a JP bubble is on)
    subs = []
    for i, (who, en, fr, ar) in enumerate(txt):
        parts = E.get('split', {}).get(i) or [(0, en, fr, ar)]
        for k, (off, pen, pfr, par) in enumerate(parts):
            t0 = round(L[i] + off, 2)
            t1 = round(L[i] + parts[k + 1][0], 2) if k + 1 < len(parts) else round(min(L[i] + D[i] + 0.25, (L[i + 1] - 0.03) if i + 1 < len(L) else END + 0.3), 2)
            subs.append([t0, t1, who, pen, pfr, par])
    jp = []
    jlist = [(li, k) for li in sorted(W) for k in range(len(W[li]))]
    for (li, k), (who, j, r, e) in zip(jlist, E['jp']):
        s0, ln, _ = W[li][k]
        jp.append([round(L[li] + s0 - 0.05, 2), round(L[li] + s0 + ln + 0.6, 2), who, j, r, e])
    pans = [round(p, 2) for p in E['pans'](L, W)]
    pages = E['pages']; pwin = [[round(a, 2), round(b, 2)] for a, b in E['page_win'](L)]
    gc = [round(L[1] - 0.1, 2), round(L[1] + D[1] + 0.9, 2)] if E.get('guide_cover', True) else [999, 999]
    yposes = [POSES[p] for p in E['ypose']]; aposes = [POSES[p] for p in E['apose']]
    yfaces = E['yface']; afaces = E['aface']
    esub = E['esub']; hc = E['hc']
    fx = E.get('fx', lambda L: [])(L)
    yitem_t = [round(x, 2) for x in E.get('yitem_t', lambda L: [0, 0])(L)]
    yrig = rig_with_items(yusuf_rig, 'y', E.get('yitem', ''), 'R')
    arig = rig_with_items(amira_rig, 'a', BOOK, 'L')
    arig_end = rig_with_items(amira_rig, 'e', '', 'L')
    scene = E['scene'](T, kenji, obaachan, tanaka)
    cov = E['cover']
    PAGES = "".join(page_html(f"gp{k}", p['chap'], p['title'], p['body'], p.get('chips', [])) for k, p in enumerate(pages))
    ch = E['ch']
    html = f'''<!doctype html><html><head><meta charset="utf-8"><style>
{font_css(bool(E.get('world')))}
html,body{{margin:0;width:540px;height:960px;overflow:hidden;background:{E['bg']}}}
*{{box-sizing:border-box}} .abs{{position:absolute}}
</style></head><body>
<div id="stage" class="abs" style="left:0;top:0;width:540px;height:960px;overflow:hidden;transform-origin:50% 60%">
{('<iframe id="w3d" class="abs" style="left:0;top:0;width:540px;height:960px;border:0" src="' + E['world']['url'] + '"></iframe>') if E.get('world') else ('<svg class="abs" style="left:0;top:0" width="540" height="960" viewBox="0 0 540 960"><g id="world">' + scene + '</g></svg>')}
<svg class="abs" style="left:0;top:0" width="540" height="960" viewBox="0 0 540 960">
 <g id="chars"><ellipse cx="141" cy="934" rx="92" ry="14" fill="#000" opacity=".28" filter="url(#bl)"/><ellipse cx="395" cy="934" rx="92" ry="14" fill="#000" opacity=".28" filter="url(#bl)"/>
 <defs><filter id="bl"><feGaussianBlur stdDeviation="4"/></filter><filter id="ol"><feMorphology in="SourceAlpha" operator="dilate" radius="2" result="d"/><feFlood flood-color="#2A2522"/><feComposite in2="d" operator="in" result="o"/><feMerge><feMergeNode in="o"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>
 <g filter="{'url(#ol)' if E.get('world') else 'none'}"><g id="Y" transform="translate(8 424) scale(1.33)">{yrig}</g>
 <g id="A" transform="translate(262 424) scale(1.33)">{arig}</g></g></g>
</svg>
<div id="fxl" class="abs" style="left:0;top:0;width:540px;height:960px"></div>
</div>
<div class="abs" style="right:24px;top:24px;font:700 18px Fredoka;color:{E.get('wordmark', '#1F2A24')}">Salam Tokyo</div>
<div id="cov" class="abs" style="left:0;right:0;top:250px;text-align:center">
  <div style="display:inline-block;background:rgba(20,28,24,.55);border-radius:26px;padding:18px 30px 22px;box-shadow:0 10px 30px rgba(0,0,0,.25)">
  <div style="font:800 22px Nunito;color:#fff;text-shadow:0 2px 6px rgba(0,0,0,.35)">{cov[0]}</div>
  <div style="font:700 64px/1.02 Fredoka;color:#F2C94C;text-shadow:0 4px 12px rgba(0,0,0,.35);margin:4px 0">{cov[1]}</div>
  <div style="font:800 24px Nunito;color:#fff;text-shadow:0 2px 6px rgba(0,0,0,.35)">{cov[2]}</div></div>
  <div style="margin-top:12px"><span style="font:900 20px {JP};color:#1F2A24;background:#fff;border-radius:999px;padding:6px 18px;box-shadow:0 6px 14px rgba(0,0,0,.2)">{cov[3]}</span></div>
</div>
<div id="sub" class="abs" style="z-index:20;left:24px;right:24px;top:60px;text-align:center;background:rgba(16,22,19,.88);border-radius:18px;padding:12px 16px;opacity:0">
<div id="sp" style="font:800 12px Nunito;letter-spacing:.12em;margin-bottom:4px"></div>
<div id="en" style="font:800 27px/1.2 Nunito;color:#fff"></div>
<div id="fr" style="font:600 14px/1.3 Nunito;color:#E8E8E8;margin-top:5px"></div>
<div id="ar" dir="rtl" style="font:600 16px/1.4 PlexAr,sans-serif;color:#E8E8E8;margin-top:3px"></div></div>
<div id="jbub" class="abs" style="z-index:25;left:40px;right:40px;top:64px;opacity:0;background:#fff;border:3px solid #9A3D5A;border-radius:20px;padding:10px 14px 12px;text-align:center;box-shadow:0 12px 24px rgba(0,0,0,.2)">
  <div id="jwho" style="font:900 11px Nunito;letter-spacing:.14em;color:#9A3D5A"></div>
  <div id="jen" style="font:800 25px/1.2 Nunito;color:#1F2A24;margin-top:3px"></div>
  <div id="jjp" style="font:700 17px/1.3 {JP};color:#4E5A53;margin-top:4px"></div>
  <div id="jro" style="display:none"></div></div>
<img id="gcover" class="abs" src="guidecover.png" style="z-index:30;left:118px;top:232px;width:230px;opacity:0;border-radius:6px;box-shadow:0 18px 40px rgba(0,0,0,.3);transform-origin:60% 100%">
{PAGES}
<div id="end1" class="abs" style="z-index:40;left:0;top:0;width:540px;height:960px;background:#FBF6EE;opacity:0">
  <svg class="abs" style="left:0;top:0" width="540" height="960" viewBox="0 0 540 960"><g id="EA" transform="translate(135 430) scale(1.35)">{arig_end}</g></svg>
  <div id="cpill" class="abs" style="left:150px;top:880px;font:900 14px Nunito;background:#E8A0B4;color:#1F2A24;border-radius:999px;padding:7px 14px">Comment HALAL → free Halal Card + 10% off</div>
</div>
<div id="esub" class="abs" style="z-index:45;left:28px;right:28px;top:60px;opacity:0;background:#fff;border:3px solid #E8A0B4;border-radius:22px;padding:12px 18px;text-align:center">
  <div style="font:800 12px Nunito;letter-spacing:.14em;color:#9A3D5A">AMIRA</div>
  <div id="een" style="font:700 24px/1.18 Fredoka;color:#1F2A24"></div>
  <div id="efr" style="font:600 13px/1.35 Nunito;color:#4E5A53;margin-top:6px"></div>
  <div id="ear" dir="rtl" style="font:600 14px/1.4 PlexAr;color:#4E5A53"></div></div>
<img id="hcmid" class="abs" src="{E.get('card_img', 'halalcard.png')}" style="z-index:45;left:160px;top:190px;width:220px;opacity:0;border-radius:14px;box-shadow:0 18px 40px rgba(0,0,0,.35)">
<img id="hcbig" class="abs" src="{E.get('card_img', 'halalcard.png')}" style="z-index:46;left:150px;top:236px;width:240px;opacity:0;border-radius:16px;box-shadow:0 18px 40px rgba(0,0,0,.3)">
<div id="end2" class="abs" style="z-index:50;left:0;top:0;width:540px;height:960px;background:#FBF6EE;opacity:0;display:flex;flex-direction:column;align-items:center;padding-top:120px;gap:22px">
  <div style="text-align:center;padding:0 36px"><div style="font:900 12px Nunito;letter-spacing:.16em;color:#2F6B4F">THE SALAM TOKYO GUIDE</div>
  <div style="font:700 32px/1.12 Fredoka;color:#1F2A24;margin-top:8px">{ch[0]}</div>
  <div style="font:600 15px/1.35 Nunito;color:#4E5A53;margin-top:6px">{ch[1]}</div>
  <div dir="rtl" style="font:600 16px/1.4 PlexAr;color:#4E5A53">{ch[2]}</div></div>
  <img id="ecover" src="guidecover.png" style="width:250px;border-radius:8px;box-shadow:0 18px 40px rgba(0,0,0,.25)">
  <div id="epill" style="font:800 22px Nunito;background:#2F6B4F;color:#fff;padding:14px 28px;border-radius:999px">salamtokyo.com</div>
  <div id="ebub" style="font:800 19px Nunito;color:#1F2A24;background:#fff;border:3px solid #E8A0B4;border-radius:14px;padding:8px 16px">AMIRA: Get yours at <span style="color:#2F6B4F">salamtokyo.com!</span></div>
</div>
<script>
const L={json.dumps(L)}, D={json.dumps(D)}, END={END}, CTA={CTA}, GET={GET};
const SUBS={json.dumps(subs, ensure_ascii=False)}, JPB={json.dumps(jp, ensure_ascii=False)};
const SHOTS={json.dumps(E['world']['shots'](L, W) if E.get('world') else [])}, WHIP=0.55;
window.WHIPS = SHOTS.slice(1).map(s=>[s[0]-WHIP, s[0]]);
function camAt(t){{ let i=0; for(let k=0;k<SHOTS.length;k++) if(t>=SHOTS[k][0]-WHIP) i=k;
  const sh=SHOTS[i], nx=SHOTS[i+1]; const dur=(nx?nx[0]:sh[0]+30)-sh[0];
  const u=cl((t-sh[0])/dur); let c=sh[1].map((v,k)=>lerp(v,sh[2][k],u));
  if(i>0 && t<sh[0]){{ const pv=SHOTS[i-1]; const pd=sh[0]-pv[0]; const pc=pv[1].map((v,k)=>lerp(v,pv[2][k],cl((t-pv[0])/pd)));
     const q=eio(cl((t-(sh[0]-WHIP))/WHIP)); c=pc.map((v,k)=>lerp(v,sh[1][k],q)); }}
  return c; }}
const PANS={json.dumps(pans)}, PW={json.dumps(pwin)}, GC={json.dumps(gc)};
const YP={json.dumps(yposes)}, AP={json.dumps(aposes)}, YF={json.dumps(yfaces)}, AF={json.dumps(afaces)};
const PIV={json.dumps(PIV)}, FACES={json.dumps(FACES)};
const HIDE={json.dumps(E.get('hide', lambda L: [])(L))}, ACT={json.dumps(E.get('act', lambda L: {})(L))}, VST={json.dumps(E.get('vstate', lambda L: [])(L))};
const HCM={json.dumps([round(x,2) for x in E.get('hc_mid', lambda L: [999, 999])(L)])}, VW={json.dumps(E.get('vwave', lambda L, W: [])(L, W))};
const ESUB={json.dumps(esub, ensure_ascii=False)}, HC={json.dumps(hc)}, FX={json.dumps(fx, ensure_ascii=False)}, YIT={json.dumps(yitem_t)};
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)), lerp=(a,b,t)=>a+(b-a)*t;
const eo=t=>1-Math.pow(1-t,3), eio=t=>t<.5?4*t*t*t:1-Math.pow(-2*t+2,3)/2;
const back=t=>{{const c1=1.70158,c3=c1+1;return 1+c3*Math.pow(t-1,3)+c1*Math.pow(t-1,2);}};
const prog=(t,s,d)=>cl((t-s)/d);
function win(t,s,e,fi=.25,fo=.2){{if(t<s||t>e)return 0;return Math.min(cl((t-s)/fi),cl((e-t)/fo));}}
const $=id=>document.getElementById(id);
function lineAt(t){{let i=-1; for(let k=0;k<L.length;k++) if(t>=L[k]-0.15) i=k; return i;}}
function poseAt(P,t){{ const i=lineAt(t); if(i<0) return P[0]; const a=P[Math.max(0,i-1)], b=P[i]; const q=eio(prog(t,L[i]-0.15,.35)); return b.map((v,k)=>lerp(i>0?a[k]:b[k],v,q)); }}
function applyRig(p,P,talk,t){{
  const pv=PIV[p==='e'?'a':p];
  const r=(id,deg,c)=>{{const e=$(p+id); if(e) e.setAttribute('transform',`rotate(${{deg}} ${{c[0]}} ${{c[1]}})`);}};
  r('Up',P[0]+Math.sin(t*1.7)*0.8,pv.up); r('Head',P[1]+(talk?Math.sin(t*16)*2.2:Math.sin(t*1.3)*1),pv.head);
  r('ArmL',P[2]+Math.sin(t*1.9)*1.5,pv.armL); r('ForeL',P[3],pv.foreL); r('ArmR',P[4]-Math.sin(t*2.1)*1.5,pv.armR); r('ForeR',P[5],pv.foreR);
}}
function face(p,name){{ for(const f of FACES[p==='e'?'a':p]) {{ const e=$(p+'F-'+f); if(e) e.setAttribute('opacity', f===name?1:0); }} }}
function speaking(t,who){{ for(const s of SUBS) if(t>=s[0]&&t<s[1]&&s[2]===who) return true; return false; }}
window.render=function(t){{
  if(SHOTS.length){{ const f=$('w3d'); if(f&&f.contentWindow&&f.contentWindow.renderFrame) f.contentWindow.VSTATE=VST; f.contentWindow.ACT=ACT; f.contentWindow.renderFrame(t, camAt(t)); }}
  else {{ let camX=0; for(const p of PANS) camX+=540*eio(prog(t,p,.8)); $('world').setAttribute('transform',`translate(${{-camX}} 0)`); }}
  const li=Math.max(0,lineAt(t)); const zs=1+0.025*eo(prog(t,L[li]||0,4));
  $('stage').style.transform=`scale(${{zs}})`;
  const yt=speaking(t,'Yusuf'), at=speaking(t,'Amira');
  const yb=Math.abs(Math.sin(t*(yt?7:2)))*(yt?-4:-1.5), ab=Math.abs(Math.sin(t*(at?7:2)+1))*(at?-4:-1.5);
  $('Y').setAttribute('transform',`translate(8 ${{424+yb}}) scale(1.33)`); $('A').setAttribute('transform',`translate(262 ${{424+ab}}) scale(1.33)`);
  applyRig('y',poseAt(YP,t),yt,t); applyRig('a',poseAt(AP,t),at,t);
  face('y',YF[li]); face('a',AF[li]);
  {{ const hid=HIDE.some(w=>t>=w[0]&&t<w[1]); const c=$('chars'); if(c) c.style.opacity=hid?0:1; }}
  const yi=$('yItem'); if(yi) yi.setAttribute('opacity',(t>=YIT[0]&&t<YIT[1])?1:0);
  const ai=$('aItem'); if(ai) ai.setAttribute('opacity',t>=L[1]-0.3?1:0);
  // cover
  const cv=1-cl((t-1.35)/.3); $('cov').style.opacity=cv; $('cov').style.transform=`scale(${{lerp(1.04,1,cl(t/.4))}})`;
  // subtitles
  let s=null; for(const x of SUBS) if(t>=x[0]&&t<x[1]) {{s=x;break;}}
  let jb=null; for(const x of JPB) if(t>=x[0]&&t<x[1]) {{jb=x;break;}}
  if(s&&!jb&&t>1.3){{ if($('en').textContent!==s[3]){{ $('sp').textContent=s[2].toUpperCase(); $('sp').style.color=s[2]==='Yusuf'?'#9FD8B8':'#F4B6C8';
     $('en').textContent=s[3]; $('fr').textContent=s[4]; $('ar').textContent=s[5]; }}
     $('sub').style.opacity=Math.min(1,win(t,s[0],s[1],.12,.1)*1.0+((t-s[0]<.12&&SUBS.indexOf(s)>0&&SUBS[SUBS.indexOf(s)-1][1]>=s[0]-0.05)?1:0)); }}
  else $('sub').style.opacity=0;
  if(jb){{ const o=win(t,jb[0],jb[1],.15,.2); $('jbub').style.opacity=o; $('jbub').style.transform=`scale(${{lerp(.85,1,cl(o*1.4))}})`;
     $('jwho').textContent=jb[2]; $('jjp').textContent=jb[3]; $('jro').textContent=jb[4]; $('jen').textContent=jb[5]; }} else $('jbub').style.opacity=0;
  // guide cover + pages
  const g=win(t,GC[0],GC[1],.25,.3); $('gcover').style.opacity=g; $('gcover').style.transform=`scale(${{lerp(.5,1,back(prog(t,GC[0],.45)))}}) rotate(${{lerp(-14,-5,eo(prog(t,GC[0],.6)))}}deg)`;
  PW.forEach((w,k)=>{{ const o=win(t,w[0],w[1],.25,.25), e=$('gp'+k); e.style.opacity=o; e.style.transform=`scale(${{lerp(.6,1,back(prog(t,w[0],.45)))}}) rotate(-1.5deg)`; }});
  const hm=win(t,HCM[0],HCM[1],.25,.25); $('hcmid').style.opacity=hm; $('hcmid').style.transform=`scale(${{lerp(.55,1,back(prog(t,HCM[0],.45)))}}) rotate(${{lerp(-10,-3,eo(prog(t,HCM[0],.6)))}}deg)`;
  // fx
  let fh=''; for(const f of FX) {{ if(t>=f[1]&&t<f[2]) {{ const q=eo(prog(t,f[1],.3)); const x=f[3], y=f[4]-q*14+Math.sin(t*6)*3;
     fh+=`<div class="abs" style="left:${{x}}px;top:${{y}}px;font-size:${{f[5]||40}}px;opacity:${{win(t,f[1],f[2],.15,.2)}};transform:scale(${{lerp(.5,1,back(prog(t,f[1],.35)))}})">${{f[0]}}</div>`; }} }}
  $('fxl').innerHTML=fh;
  // ending
  const e1=cl((t-CTA+0.3)/.35); $('end1').style.opacity=e1;
  applyRig('e',[0,2,10,-30,-20,-40],t>=CTA&&t<CTA+GET,t); face('e', t>CTA+GET-1.5?'smug':'happy');
  const ESo=(t>=CTA&&t<CTA+GET); $('esub').style.opacity=ESo?1:0;
  if(ESo) {{ let es=ESUB[0]; for(const x of ESUB) if(t>=CTA+x[0]) es=x; if($('een').textContent!==es[1]){{ $('een').textContent=es[1]; $('efr').textContent=es[2]; $('ear').textContent=es[3]; }} }}
  const h=win(t,CTA+HC[0],CTA+HC[1],.25,.25); $('hcbig').style.opacity=h; $('hcbig').style.transform=`scale(${{lerp(.6,1,back(prog(t,CTA+HC[0],.45)))}}) rotate(${{lerp(-8,-2,eo(prog(t,CTA+HC[0],.6)))}}deg)`;
  $('cpill').style.opacity=(t>=CTA+0.3&&t<CTA+GET&&h<0.1)?1:0;
  const e2=cl((t-(CTA+GET-0.15))/.35); $('end2').style.opacity=e2;
  $('ecover').style.transform=`scale(${{lerp(.75,1,back(prog(t,CTA+GET,.5)))}}) rotate(${{lerp(-6,-2,eo(prog(t,CTA+GET,.6)))}}deg)`;
  const pp=prog(t,CTA+GET+.3,.4); $('epill').style.transform=`scale(${{t>CTA+GET+.8?1+Math.sin((t-CTA-GET-.8)*6)*.04:lerp(.6,1,back(pp))}})`;
  $('ebub').style.opacity=prog(t,CTA+GET+.1,.3);
}};
render(0);
</script></body></html>'''
    name = E['name']
    open(f"{V}/{name}.html", "w", encoding="utf-8").write(html)
    json.dump({'L': L, 'D': D, 'END': END, 'CTA': CTA, 'DUR': DUR, 'GET': GET, 'W': M['W']}, open(f"{V}/{name}_times.json", "w"))
    return L, END, CTA, DUR


def T(x, y, s, fs=22, c="#1F2A24", w=700, fam=JP):
    return f'<text x="{x}" y="{y}" text-anchor="middle" font-family="{fam}" font-weight="{w}" font-size="{fs}" fill="{c}">{s}</text>'


if __name__ == "__main__":
    import eps2
    print(build(eps2.EPS[sys.argv[1]]))
