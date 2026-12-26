export default ({T,M,fiche,style,perso})=>{
 const f={...fiche,
  peau:fiche.peau||'#D2B48C',
  cheveux:fiche.cheveux||'#8A8A8A',
  coupe:fiche.coupe||'cote',
  haut:fiche.haut||'#4F6A86',      // bleu calme
  bas:fiche.bas||'#5A5A5A',
  interieur:fiche.interieur||'#F3F0E8',
  chaussures:fiche.chaussures||'#6B4F3A',
  lunettes:fiche.lunettes!==false,
  barbe:fiche.barbe||'#8A8A8A',
  taille:fiche.taille||1.78,
  iris:'#4A3A2C',
  sourcils:'#8A8A8A'
 };
 const G=perso(f,style,M);
 // montre simple au poignet (détail paternel)
 const bracelet=M('#8C7A5A',{metalness:.35,roughness:.4});
 const montre=new T.Mesh(new T.CylinderGeometry(.032,.032,.018,16),bracelet);
 montre.rotation.z=Math.PI/2;montre.position.set(-.34,.88,.06);G.add(montre);
 return G;
};
