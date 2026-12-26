export default ({T,M,fiche,style,perso})=>{
 const f={...fiche,
  peau:fiche.peau||'#D2B48C',
  cheveux:fiche.cheveux||'#5A3A2A',
  coupe:'chignon',
  haut:fiche.haut||'#7A8F6A',
  bas:fiche.bas||'#6B5B4B',
  robe:true,
  chaussures:fiche.chaussures||'#CBB8A3',
  femme:true,
  taille:fiche.taille||1.62,
  iris:'#5A3E2B',
  sourcils:'#5A3A2A'
 };
 const G=perso(f,style,M);
 const u=(f.taille||1.62)/352;
 // collier simple, posé sur le buste (suit la posture via maj)
 const or=M('#D8C27A',{metalness:.45,roughness:.28});
 const collier=new T.Mesh(new T.TorusGeometry(18*u,2.2*u,10,28,Math.PI),or);
 G.add(collier);
 const _maj=G.userData.maj;
 G.userData.maj=(q,tex)=>{
  _maj(q,tex);
  const assis=q.assis?1:0,t=q.t||0;
  const saut=q.geste==='saute'?Math.abs(Math.sin((q.u||0)*7))*48:(q.geste==='danse'?Math.abs(Math.sin(t*6))*10:((q.geste==='court'||q.geste==='marche'||q.marche)?Math.abs(Math.sin(t*(q.geste==='court'?13:8)))*6:0));
  const H=(assis?74:136)+saut;
  const inc=(q.geste==='salue_bas'?.75: q.geste==='pleure'?.22:0);
  const pen=(q.geste==='danse'?.16*Math.sin(t*6):.02*(Math.sin(t*1.3+1)*.6+Math.sin(t*2.9+1.7)*.3)) + (q.geste==='rit'?.05*Math.sin(t*16):0);
  collier.position.set(0,(H+93)*u,8*u);
  collier.rotation.set(Math.PI/2+inc*.5,0,Math.PI+pen);
 };
 return G;
};
