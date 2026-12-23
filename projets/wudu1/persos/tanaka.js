export default ({T,M,fiche,style,perso})=>{
 // Employé de bureau japonais plus âgé, chemise blanche, air pensif et calme
 const f={...fiche,
  peau:fiche.peau||'#F0D6B8',
  cheveux:fiche.cheveux||'#6b6b6b',
  coupe:fiche.coupe||'cote',
  haut:'#f2f1ee',        // chemise blanche
  bas:'#575a61',         // pantalon sobre
  interieur:'#f2f1ee',
  chaussures:'#3b2f2a',
  cravate:'',
  lunettes:fiche.lunettes!==false,
  taille:fiche.taille||1.7,
  sourcils:'#6a6a6a',
  iris:'#3f342c'
 };
 return perso(f,style,M);
};
