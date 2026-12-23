export default ({T,M,fiche,style,perso})=>{
 // Jeune employé de bureau japonais, costume gris sans cravate, lunettes, air curieux et un peu maladroit
 const f={...fiche,
  peau:fiche.peau||'#FFDBAC',
  cheveux:fiche.cheveux||'#1f1f1f',
  coupe:fiche.coupe||'court',
  haut:'#7a8088',        // veste costume gris
  bas:'#4b5058',         // pantalon gris
  interieur:'#f6f4ef',   // chemise claire, sans cravate
  chaussures:'#2e2e2e',
  cravate:'',
  lunettes:true,
  taille:fiche.taille||1.75,
  sourcils:'#2a2a2a',
  iris:'#4a3728'
 };
 return perso(f,style,M);
};
