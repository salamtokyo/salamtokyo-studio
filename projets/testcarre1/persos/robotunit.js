export default ({T,M,fiche,style,perso})=>{
 const G=new T.Group();
 const u=(fiche.taille||0.5)/0.5;
 const blanc=M('#F4F4F1',{roughness:.55,metalness:.15});
 const orange=M('#F28A2E',{roughness:.5,metalness:.2});
 const gris=M('#7A7F86',{roughness:.6,metalness:.25});
 const noir=M('#1E2228',{roughness:.4,metalness:.2});
 const verre=new T.MeshStandardMaterial({color:'#9ED8E6',roughness:.15,metalness:.25,transparent:true,opacity:.55});
 const oeilMat=new T.MeshBasicMaterial({color:'#7FE7FF'});
 const boucheMat=new T.MeshBasicMaterial({color:'#7FE7FF'});

 const corps=new T.Mesh(new T.BoxGeometry(.62*u,.34*u,.44*u),blanc);
 corps.position.y=.30*u; corps.castShadow=true; corps.receiveShadow=true; G.add(corps);
 const bande=new T.Mesh(new T.BoxGeometry(.64*u,.08*u,.46*u),orange);
 bande.position.y=.30*u; bande.castShadow=true; G.add(bande);
 const dessus=new T.Mesh(new T.BoxGeometry(.56*u,.06*u,.38*u),orange);
 dessus.position.set(0,.50*u,0); dessus.castShadow=true; G.add(dessus);
 // couvercle coffre
 const coffre=new T.Mesh(new T.BoxGeometry(.42*u,.04*u,.30*u),blanc);
 coffre.position.set(0,.54*u,-.02*u); coffre.castShadow=true; G.add(coffre);
 const poignee=new T.Mesh(new T.BoxGeometry(.14*u,.03*u,.04*u),gris);
 poignee.position.set(0,.56*u,.12*u); G.add(poignee);

 // ecran visage
 const ecranCadre=new T.Mesh(new T.BoxGeometry(.34*u,.20*u,.03*u),noir);
 ecranCadre.position.set(0,.34*u,.225*u); G.add(ecranCadre);
 const ecran=new T.Mesh(new T.PlaneGeometry(.30*u,.16*u),new T.MeshBasicMaterial({color:'#14242B'}));
 ecran.position.set(0,.34*u,.241*u); G.add(ecran);

 function eye(x){
  const g=new T.Group(); g.position.set(x,.355*u,.246*u);
  const blancO=new T.Mesh(new T.PlaneGeometry(.085*u,.055*u),oeilMat); g.add(blancO);
  const pup=new T.Mesh(new T.PlaneGeometry(.022*u,.022*u),new T.MeshBasicMaterial({color:'#0A1A20'})); pup.position.z=.001; g.add(pup);
  const lidT=new T.Mesh(new T.PlaneGeometry(.095*u,.04*u),new T.MeshBasicMaterial({color:'#14242B'})); lidT.position.set(0,.03*u,.002); g.add(lidT);
  const lidB=new T.Mesh(new T.PlaneGeometry(.095*u,.03*u),new T.MeshBasicMaterial({color:'#14242B'})); lidB.position.set(0,-.03*u,.002); g.add(lidB);
  const brow=new T.Mesh(new T.PlaneGeometry(.085*u,.012*u),oeilMat); brow.position.set(0,.045*u,.002); g.add(brow);
  return {g,pup,lidT,lidB,brow,blancO};
 }
 const L=eye(-.065*u), R=eye(.065*u); G.add(L.g,R.g);
 const bouche=new T.Mesh(new T.PlaneGeometry(.06*u,.012*u),boucheMat);
 bouche.position.set(0,.285*u,.246*u); G.add(bouche);

 // antenne
 const tige=new T.Mesh(new T.CylinderGeometry(.008*u,.008*u,.16*u,10),gris);
 tige.position.set(.16*u,.58*u,-.05*u); G.add(tige);
 const boule=new T.Mesh(new T.SphereGeometry(.025*u,12,12),orange);
 boule.position.set(.16*u,.67*u,-.05*u); G.add(boule);

 // pare-chocs / details
 const pare=new T.Mesh(new T.BoxGeometry(.66*u,.06*u,.10*u),orange);
 pare.position.set(0,.16*u,.20*u); G.add(pare);
 const pareA=new T.Mesh(new T.BoxGeometry(.66*u,.06*u,.10*u),orange);
 pareA.position.set(0,.16*u,-.20*u); G.add(pareA);
 const feuL=new T.Mesh(new T.CircleGeometry(.03*u,16),new T.MeshBasicMaterial({color:'#FFCC66'}));
 feuL.position.set(-.24*u,.17*u,.256*u); G.add(feuL);
 const feuR=feuL.clone(); feuR.position.x=.24*u; G.add(feuR);
 const feuAL=new T.Mesh(new T.CircleGeometry(.025*u,16),new T.MeshBasicMaterial({color:'#FF5A4A'}));
 feuAL.position.set(-.24*u,.17*u,-.256*u); feuAL.rotation.y=Math.PI; G.add(feuAL);
 const feuAR=feuAL.clone(); feuAR.position.x=.24*u; G.add(feuAR);

 // roues 6
 const roues=[];
 const wheelGeo=new T.CylinderGeometry(.085*u,.085*u,.05*u,18);
 const pneu=M('#2A2D31',{roughness:.9,metalness:.05});
 const jante=M('#C8CDD2',{roughness:.35,metalness:.5});
 for(const sx of[-1,1]) for(const zi of[-1,0,1]){
  const w=new T.Group();
  w.position.set(sx*.33*u,.085*u,zi*.16*u);
  w.rotation.z=Math.PI/2;
  const pneuM=new T.Mesh(wheelGeo,pneu); pneuM.castShadow=true; w.add(pneuM);
  const j=new T.Mesh(new T.CylinderGeometry(.04*u,.04*u,.054*u,12),jante); w.add(j);
  G.add(w); roues.push(w);
 }
 // essieux
 for(const zi of[-1,0,1]){
  const ax=new T.Mesh(new T.CylinderGeometry(.02*u,.02*u,.62*u,8),gris);
  ax.rotation.z=Math.PI/2; ax.position.set(0,.085*u,zi*.16*u); G.add(ax);
 }

 // petite lumiere antenne
 const glow=new T.PointLight('#7FE7FF',0,1.5); glow.position.set(.16*u,.67*u,-.05*u); G.add(glow);

 G.traverse(o=>{if(o.isMesh){o.castShadow=true; o.receiveShadow=true;}});
 // planes/lights shouldn't cast shadow weirdly
 ecran.castShadow=false; bouche.castShadow=false;
 L.blancO.castShadow=false; R.blancO.castShadow=false; L.pup.castShadow=false; R.pup.castShadow=false;
 L.lidT.castShadow=false; L.lidB.castShadow=false; R.lidT.castShadow=false; R.lidB.castShadow=false;
 L.brow.castShadow=false; R.brow.castShadow=false;
 feuL.castShadow=false; feuR.castShadow=false; feuAL.castShadow=false; feuAR.castShadow=false;

 const baseY=0;
 G.userData.maj=(q,tex)=>{
  const t=q.t||0;
  const parler=!!q.parle;
  const marche=!!q.marche || q.geste==='marche' || q.geste==='court';
  const triste=(q.e?.happy??0) < 0.3;
  const open=Math.max(0,Math.min(1,q.e?.open ?? 0.75));
  const lookx=Math.max(-1,Math.min(1,q.e?.lookx||0));
  const looky=Math.max(-1,Math.min(1,q.e?.looky||0));
  const bob = Math.sin(t*(marche?10:3))*(marche?.012:.004)*u;
  const tilt = (q.geste==='salue'? Math.sin(t*6)*.12 : q.geste==='refuse'? Math.sin(t*10)*.18 : Math.sin(t*1.5)*.02);
  G.position.set(q.x||0,(q.y||0)+baseY+bob,q.z||0);
  G.rotation.set(0,q.ry||0,0);
  corps.rotation.z=tilt*0.4;
  bande.rotation.z=tilt*0.4;
  dessus.rotation.z=tilt*0.4;
  ecranCadre.rotation.z=tilt*0.2;
  ecranCadre.position.y=.34*u + bob*0.2;
  ecran.position.y=.34*u + bob*0.2;
  // screen group follow
  const sy=.34*u + bob*0.2;
  ecranCadre.position.y=sy; ecran.position.y=sy;
  L.g.position.y=.355*u + bob*0.2; R.g.position.y=.355*u + bob*0.2;
  bouche.position.y=.285*u + bob*0.2;
  L.g.rotation.z=tilt*0.2; R.g.rotation.z=tilt*0.2; bouche.rotation.z=tilt*0.2;

  // sad digital eyes
  const sad=0.85 - (q.e?.happy||0)*0.6; // mostly sad
  for(const E of [L,R]){
   const sgn = E===L?1:-1;
   E.brow.rotation.z = sgn*sad*.55;
   E.brow.position.y = .042*u - sad*.01*u;
   E.lidT.position.y = (0.02 + (1-open)*0.035 + sad*0.01)*u;
   E.lidB.position.y = (-0.028 - (1-open)*0.02)*u;
   E.pup.position.x = lookx*.018*u;
   E.pup.position.y = looky*.01*u;
   E.blancO.scale.y = 0.7 + open*0.5;
  }
  // mouth talk
  const m = parler ? (0.02 + (q.bouche||0)*0.08) : 0.012;
  bouche.scale.y = parler ? (0.6 + (q.bouche||0)*3.5) : 1;
  bouche.scale.x = parler ? (1 + (q.bouche||0)*0.3) : 1;
  bouche.position.y = (.285*u + bob*0.2) - (parler?(q.bouche||0)*.006*u:0);

  // wheels roll
  const speed = marche ? (q.geste==='court'?14:8) : 0.4;
  for(const w of roues) w.rotation.x = t*speed;
  // antenna wobble
  tige.rotation.z = Math.sin(t*2.5)*.08 + (parler?Math.sin(t*12)*.05:0);
  tige.position.x=.16*u + Math.sin(t*2.5)*.008*u;
  boule.position.x=.16*u + Math.sin(t*2.5)*.018*u;
  boule.position.y=.67*u + Math.abs(Math.sin(t*2.5))*.004*u;
  glow.intensity = 0.6 + Math.sin(t*4)*0.3 + (parler?0.6:0);

  // gesture reactions
  if(q.geste==='salue'){ corps.rotation.x = Math.sin(t*5)*.03; }
  else if(q.geste==='saute'){ G.position.y=(q.y||0)+Math.abs(Math.sin((q.u||t)*6))*.12*u; }
  else if(q.geste==='refuse'){ G.rotation.y=(q.ry||0)+Math.sin(t*10)*.2; }
  else { corps.rotation.x = Math.sin(t*1.8)*.01; }
 };
 return G;
};
