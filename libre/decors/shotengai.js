// La rue du studio habituel (engine/three/world.html), réutilisée telle quelle.
export default async ({params})=>{
 const NOMS={taiyaki:['たい焼き','.22,.1375'],senbei:['せんべい','.17,.17'],dango:['だんご','.22,.09'],onigiri:['おにぎり','.15,.14']},[n,fs]=NOMS[params.get('plat')]||['屋台','.17,.17'],p=params.get('plat') in NOMS?params.get('plat'):'senbei';
 const f=document.createElement('iframe');f.style.cssText='width:540px;height:960px;border:0;position:absolute;left:-3000px';
 f.src=`/engine/three/world.html?mode=day&arcade=1&backdrop=1&noold=1&dpr=1.34&stall=${encodeURIComponent(n)}&food=${p}.png&fs=${fs}`;document.body.append(f);
 for(let k=0;k<1200&&!f.contentWindow?.READY;k++)await new Promise(r=>setTimeout(r,250));
 if(!f.contentWindow.READY)throw new Error('rue non chargée');
 let av=null,nb=0; // une image de fond sur deux est réutilisée quand la caméra glisse doucement (deux fois plus rapide, invisible à l'œil)
 return {image(t,c){if(av&&nb%2&&Math.abs(t-av.t)<.05&&Math.max(...c.map((v,i)=>Math.abs(v-av.c[i])))<.012){nb++;return f.contentDocument.querySelector('canvas')}av={t,c};nb=1;const d=Math.hypot(c[3]-c[0],c[4]-c[1],c[5]-c[2]);f.contentWindow.MIND=d>4?5.8:3.6;f.contentWindow.renderFrame(5+t,[...c,Math.min(6,d)]);return f.contentDocument.querySelector('canvas')}};
};
