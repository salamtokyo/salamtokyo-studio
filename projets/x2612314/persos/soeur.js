export default ({T,M,fiche,style,perso})=>{
 // Petite fille de 10 ans, joyeuse, deux petites couettes
 const f={...fiche,
  peau:fiche.peau||'#E8C9A8',
  cheveux:fiche.cheveux||'#3A2518',
  coupe:'chauve', // on ajoute les couettes nous-mêmes
  haut:fiche.haut||'#F2A7C2',
  bas:fiche.bas||'#7EC8E3',
  robe:true,
  chaussures:fiche.chaussures||'#FFFFFF',
  femme:true,
  taille:fiche.taille||1.1,
  iris:'#4A3428',
  sourcils:'#3A2518'
 };
 const G=perso(f,style,M);
 const chev=M(f.cheveux,{roughness:.5});
 const ruban=M('#FF6FAE');
 const u=(f.taille||1.1)/352;
 // trouver le groupe tête (celui qui contient le visage texturé)
 let tete=null;
 for(const c of G.children){ if(c.isGroup && c.children.some(x=>x.isMesh && x.material && x.material.map && x.material.transparent)){ tete=c; break; } }
 if(!tete) return G;
 // calotte de cheveux
 const cap=new T.Mesh(new T.SphereGeometry(43*u,30,16,0,Math.PI*2,0,.95),chev); cap.position.set(0,2.5*u,1.5*u); cap.rotation.x=.12; tete.add(cap);
 const dome=new T.Mesh(new T.SphereGeometry(43*u,30,20),chev); dome.position.set(0,7*u,-8*u); dome.scale.set(1.01,1,.98); tete.add(dome);
 // frange
 const fr=new T.Mesh(new T.SphereGeometry(43.5*u,24,10,0,Math.PI*2,0,.55),chev); fr.position.set(0,5*u,4*u); fr.rotation.x=.25; tete.add(fr);
 // deux couettes
 for(const s of [-1,1]){
  const base=new T.Mesh(new T.SphereGeometry(10*u,14,12),chev); base.position.set(s*34*u,18*u,-18*u); tete.add(base);
  const rub=new T.Mesh(new T.SphereGeometry(6*u,12,10),ruban); rub.position.set(s*36*u,14*u,-22*u); rub.scale.set(1.4,.8,1); tete.add(rub);
  const queue=new T.Mesh(new T.SphereGeometry(9*u,14,12),chev); queue.position.set(s*44*u,-4*u,-28*u); queue.scale.set(.8,2.2,.8); tete.add(queue);
  const bout=new T.Mesh(new T.SphereGeometry(8*u,12,10),chev); bout.position.set(s*48*u,-28*u,-30*u); bout.scale.set(.9,1.8,.9); tete.add(bout);
 }
 return G;
};
