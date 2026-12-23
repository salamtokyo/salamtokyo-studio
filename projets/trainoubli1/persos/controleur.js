export default ({T,M,fiche,style,perso})=>{
 // base humain, puis détails de contrôleur japonais
 const f={...fiche, modele:'humain', haut: fiche.haut||'#1f2f5f', bas: fiche.bas||'#1a2448', chaussures: fiche.chaussures||'#1a1a1a', peau: fiche.peau||'#f0d6b8', cheveux: fiche.cheveux||'#f2f2f2', coupe: fiche.coupe||'court', couvre:'casquette', couvre_couleur: fiche.couvre_couleur||'#1f2f5f', lunettes:true, encre:'#2a2a2a'};
 const G=perso(f,style,M);

 const buste=G.children.find(o=>o.isGroup && o.children.some(c=>c.geometry?.type==='CapsuleGeometry' && c.position.y>0.05));
 const tete=G.children.find(o=>o.isGroup && o.children.some(c=>c.geometry?.type==='CylinderGeometry' && c.position.y<-0.01));
 const main=G.children.find(o=>o.isGroup && o!==buste && o!==tete && o.children.length===0);
 const matOr=M('#d4af37',{metalness:.7,roughness:.25});
 const matBlanc=M('#f5f5f5',{roughness:.55});
 const matMarine=M('#1f2f5f',{roughness:.75});
 const matNoir=M('#1a1a1a',{roughness:.7});

 // épaulettes dorées + détails uniforme
 if(buste){
  for(const s of[-1,1]){
   const ep=new T.Mesh(new T.BoxGeometry(.085,.015,.09),matOr);
   ep.position.set(s*0.2,0.52,0.02); ep.rotation.z=s*-0.25; buste.add(ep);
   const fr=new T.Mesh(new T.CylinderGeometry(.008,.008,.04,8),matOr);
   fr.position.set(s*0.23,0.5,0.02); fr.rotation.z=Math.PI/2; buste.add(fr);
  }
  // boutons dorés
  for(let i=0;i<4;i++){
   const b=new T.Mesh(new T.CylinderGeometry(.012,.012,.006,10),matOr);
   b.rotation.x=Math.PI/2; b.position.set(0,0.44-i*0.07,0.155); buste.add(b);
  }
  // poche poitrine + badge
  const poche=new T.Mesh(new T.BoxGeometry(.09,.07,.005),matMarine);
  poche.position.set(-0.1,0.4,0.16); buste.add(poche);
  const badge=new T.Mesh(new T.CylinderGeometry(.028,.028,.005,16),matOr);
  badge.rotation.x=Math.PI/2; badge.position.set(-0.1,0.41,0.165); buste.add(badge);
  // plaque nom
  const plaque=new T.Mesh(new T.BoxGeometry(.1,.03,.004),M('#f2e8c8',{roughness:.4,metalness:.2}));
  plaque.position.set(0.1,0.4,0.16); buste.add(plaque);
  // ceinture
  const ceint=new T.Mesh(new T.BoxGeometry(.36,.035,.22),matNoir);
  ceint.position.set(0,0.18,0.01); buste.add(ceint);
  const boucle=new T.Mesh(new T.BoxGeometry(.04,.03,.01),matOr);
  boucle.position.set(0,0.18,0.125); buste.add(boucle);
  // col blanc chemise
  const col=new T.Mesh(new T.BoxGeometry(.16,.04,.06),matBlanc);
  col.position.set(0,0.6,0.1); buste.add(col);
 }

 // insigne sur casquette
 if(tete){
  const ins=new T.Mesh(new T.CylinderGeometry(.05,.05,.006,18),matOr);
  ins.rotation.x=Math.PI/2; ins.position.set(0,0.18,0.34); tete.add(ins);
  const ins2=new T.Mesh(new T.BoxGeometry(.08,.018,.004),matOr);
  ins2.position.set(0,0.18,0.345); tete.add(ins2);
  // visière
  const vis=new T.Mesh(new T.BoxGeometry(.28,.012,.16),matNoir);
  vis.position.set(0,0.145,0.26); tete.add(vis);
 }

 // pince de contrôleur (accessoire main)
 const punchG=new T.Group();
 const corpsPunch=new T.Mesh(new T.BoxGeometry(.06,.03,.1),M('#2f3a40',{metalness:.5,roughness:.35}));
 punchG.add(corpsPunch);
 const levier=new T.Mesh(new T.BoxGeometry(.05,.015,.04),matOr); levier.position.set(0,.02,-.01); punchG.add(levier);
 const laniere=new T.Mesh(new T.TorusGeometry(.025,.004,8,16),matNoir); laniere.position.set(0,-.03,.04); laniere.rotation.y=Math.PI/2; punchG.add(laniere);
 punchG.visible=false; G.add(punchG);

 // gants blancs (remplace couleur des mains via recolor post-maj)
 const baseMaj=G.userData.maj;
 let gantsFaits=false;
 G.userData.maj=(q,tex)=>{
  baseMaj(q,tex);
  if(!gantsFaits){
   // colorer les petites sphères de main en blanc (bas du corps uniquement)
   G.traverse(o=>{
    if(o.isMesh && o.geometry?.type==='SphereGeometry'){
     const r=o.geometry.parameters?.radius||0;
     if(r>0.045 && r<0.065 && o.parent && o.parent!==tete){
      const wp=new T.Vector3(); o.getWorldPosition(wp);
      const lp=G.worldToLocal(wp.clone());
      if(lp.y < 0.95) o.material=matBlanc;
     }
    }
   });
   gantsFaits=true;
  }
  const g=q.geste||'';
  const showPunch = (g==='salue_bas' || g==='montre' || g==='donne' || q.objet==='punch');
  punchG.visible=!!showPunch;
  if(showPunch && main){
   punchG.position.copy(main.position);
   punchG.position.y += .02;
   punchG.rotation.set(0, q.ry||0, 0);
  }
 };
 return G;
};
