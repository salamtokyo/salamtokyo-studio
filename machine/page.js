const API='https://api.github.com/repos/salamtokyo/salamtokyo-studio';
const jeton=(()=>{try{return JSON.parse(localStorage.getItem('salam.jeton'))||''}catch{return ''}})();
const $=s=>document.querySelector(s), el=(t,p={},...k)=>{const e=Object.assign(document.createElement(t),p);e.append(...k);return e};
const NOMS={a_corriger:'Correction prévue (après 9 h, voix habituelles)',propose:'Concept proposé : dis OK pour le fabriquer',doublon:'Écartée : sujet déjà publié',remplace:'Remplacée',rejete:'Concept refusé',a_fabriquer:'En attente de fabrication',en_fabrication:'En fabrication dans l\'atelier',refuse_regle:'Refusée par la règle anti-répétition',annule:'Annulée',idee:'Idée',script:'Script écrit, vidéo en fabrication',a_valider:'Prête : à toi de choisir',a_revoir:'Prête, mais à revoir',programme:'Programmée',refuse:'Refusée'};
const jour=d=>d?new Date(d+'T12:00').toLocaleDateString('fr-FR',{weekday:'long',day:'numeric',month:'numeric'}):'sans date';
async function lire(p){const r=await fetch(p+'?t='+Date.now(),{cache:'no-store'});if(!r.ok)throw r.status;return r.json()}
async function concept(id,decision,box){
  if(!jeton){box.replaceChildren(el('div',{className:'pb',textContent:'Ouvre d\'abord le Studio et enregistre ta clé, puis reviens ici.'}));return}
  const r=await fetch(API+'/actions/workflows/machine-4-concept.yml/dispatches',{method:'POST',headers:{Authorization:'Bearer '+jeton,Accept:'application/vnd.github+json'},body:JSON.stringify({ref:'main',inputs:{id,decision}})});
  box.replaceChildren(el('div',{className:'etat',textContent:r.ok?(decision==='ok'?'✅ OK : elle sera fabriquée (1 par jour, voix habituelles).':'Concept refusé.'):'Échec ('+r.status+').'}));
}
async function lancer(id,decision,box){
  if(!jeton){box.replaceChildren(el('div',{className:'pb',textContent:'Ouvre d\'abord le Studio et enregistre ta clé (bouton clé), puis reviens ici.'}));return}
  box.replaceChildren(el('div',{className:'t',textContent:'Envoi…'}));
  const r=await fetch(API+'/actions/workflows/machine-3-publier.yml/dispatches',{method:'POST',headers:{Authorization:'Bearer '+jeton,Accept:'application/vnd.github+json'},body:JSON.stringify({ref:'main',inputs:{id,decision}})});
  box.replaceChildren(el('div',{className:'etat',textContent:r.ok?(decision==='oui'?'✅ Envoyé : programmation dans Buffer en cours (1 à 3 min).':'Refusée.'):'Échec ('+r.status+'). Vérifie ta clé dans le Studio.'}));
}
(async()=>{
  let sem;try{sem=await lire('semaine.json')}catch{$('#sub').textContent='La machine n\'a pas encore préparé de semaine.';return}
  const vids=sem.videos.filter(v=>!['annule','remplace','refuse'].includes(v.statut)).slice(-14).sort((a,b)=>(a.date||'9999').localeCompare(b.date||'9999'));
  const dec={};await Promise.all(vids.map(async v=>{try{dec[v.id]=await lire('decisions/'+v.id+'.json')}catch{}}));
  const leg={};await Promise.all(vids.filter(v=>v.statut==='a_valider'||v.statut==='a_revoir').map(async v=>{try{leg[v.id]=await lire('legendes/'+v.id+'.json')}catch{}}));
  const pret=v=>!dec[v.id]&&(v.statut==='a_valider'||v.statut==='a_revoir');vids.sort((a,b)=>pret(b)-pret(a)||(a.date||'9999').localeCompare(b.date||'9999'));
  const n=vids.filter(v=>!dec[v.id]&&(v.statut==='a_valider'||v.statut==='a_revoir')).length;
  $('#sub').textContent=n?`${n} vidéo${n>1?'s':''} attend${n>1?'ent':''} ton choix. Oui = programmée à 19 h le jour indiqué.`:'Rien à valider pour l\'instant.';
  const m=$('#m');if(!vids.length)m.append(el('div',{className:'vide',textContent:'Vide.'}));
  for(const v of vids){
    const st=dec[v.id]?.statut||v.statut, c=el('div',{className:'c'});
    c.append(el('h2',{textContent:jour(v.date)+(v.titre?' · '+v.titre:'')+(v.remake?' · remake':'')}),el('div',{className:'tags',textContent:[v.decor&&'décor : '+v.decor,v.intro&&'intro : '+v.intro,v.format&&'format : '+v.format,v.style&&'style : '+v.style,v.scenario&&'scénario : '+v.scenario].filter(Boolean).join(' · ')}),el('div',{className:'t',textContent:v.idee}),el('div',{className:'etat',textContent:NOMS[st]||st}));
    if(dec[v.id]?.programme_le)c.append(el('div',{className:'t',textContent:'Sortie : '+new Date(dec[v.id].programme_le).toLocaleString('fr-FR',{weekday:'long',day:'numeric',month:'numeric',hour:'2-digit',minute:'2-digit'})}));
    if(v.statut==='a_valider'||v.statut==='a_revoir'){
      c.append(el('video',{src:'../out/'+v.id+'.mp4',controls:true,preload:'metadata',playsInline:true}));
      (v.controle?.problemes||[]).forEach(p=>c.append(el('div',{className:'pb',textContent:'⚠️ '+p})));
      if(leg[v.id])c.append(el('details',{},el('summary',{textContent:'Légende'}),el('div',{className:'leg',textContent:leg[v.id].instagram})));
      if(!dec[v.id]){const box=el('div',{className:'b'});box.append(el('button',{className:'oui',textContent:'Oui, publier',onclick:()=>lancer(v.id,'oui',box)}),el('button',{className:'non',textContent:'Non',onclick:()=>lancer(v.id,'non',box)}));c.append(box)}
    }
    if(v.statut==='propose'||(v.statut==='a_revoir'&&v.refaire_voix)){const box=el('div',{className:'b'});box.append(el('button',{className:'oui',textContent:v.statut==='propose'?'OK, fabrique-la':'OK, refais les voix',onclick:()=>concept(v.id,'ok',box)}),el('button',{className:'non',textContent:'Non',onclick:()=>concept(v.id,'non',box)}));c.append(box)}
    if(v.entonnoir)c.append(el('div',{className:'tags',textContent:v.entonnoir+' · '+(v.technique||'')}));
    if(v.pourquoi)c.append(el('details',{},el('summary',{textContent:'Pourquoi cette idée'}),el('div',{className:'t',textContent:v.pourquoi+(v.accroche?' · Accroche : '+v.accroche:'')})));
    m.append(c);
  }
})();
