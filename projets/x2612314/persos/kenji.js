export default ({T,M,fiche,style,perso})=>{
 // Jeune homme japonais, ami de Yusuf, cheveux noirs soignés, style décontracté propre
 const f={...fiche,
  peau:fiche.peau||'#F0D2B0',
  cheveux:fiche.cheveux||'#1A1A1A',
  coupe:fiche.coupe||'cote',
  haut:fiche.haut||'#E8E4DC',      // t-shirt/polo clair propre
  bas:fiche.bas||'#3F6FA8',        // jean bleu
  chaussures:fiche.chaussures||'#F5F2EC',
  taille:fiche.taille||1.72,
  iris:'#2E241C',
  sourcils:'#1A1A1A'
 };
 const G=perso(f,style,M);
 // petite montre sobre
 const bracelet=M('#4A4A4A',{metalness:.3,roughness:.5});
 const montre=new T.Mesh(new T.CylinderGeometry(.03,.03,.016,16),bracelet);
 montre.rotation.z=Math.PI/2;montre.position.set(-.33,.9,.06);G.add(montre);
 return G;
};
