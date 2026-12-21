"""Construit la couche interface (sous-titres, bulles, couverture, carte, fin) d'un épisode du modèle « stand »."""
import json, sys, os
sys.path.insert(0, '/home/claude/video'); os.chdir('/home/claude/video')
import story2, eps2
ep = json.load(open(sys.argv[1])); EID = ep['id']
VEND = ep.get('vendor_label', 'SELLER'); vname = 'Grandma' if ep.get('vendor', 'obaachan') == 'obaachan' else 'Seller'
t = lambda who, k: (who, ep[k]['en'], ep[k].get('fr', ''), ep[k].get('ar', ''))
E = dict(eps2.EP23UI2)
E.update(name=f'{EID}ui', voice=f'/home/claude/gem/{EID}n', card_img=f'{EID}_card.png', cover=tuple(ep['cover'][:4]),
    txt=[t('Yusuf', 'y1'), t('Amira', 'a1'), t('Yusuf', 'y2'), t(vname, 'v1'), t('Yusuf', 'y3'), t(vname, 'v2'), t('Yusuf', 'y5'), t('Amira', 'a2')],
    jp=[("WOMAN AT THE MENCHI-KATSU STAND", "うまっ！このメンチカツ、最高！", "", "So good! This menchi-katsu is the best!"),
        ("MAN AT THE YAKITORI STAND", "焼き鳥、もう一本ください！", "", "One more yakitori, please!"),
        ("YAKITORI SELLER", "はーい！", "", "Coming right up!"),
        ("AMIRA", "どうぞ。", "", "Here you go."),
        (VEND, ep['v1']['ja'], "", ep['v1']['en']),
        ("YUSUF", ep['y4']['ja'], "", ep['y4']['en']),
        (VEND, ep['v2']['ja'], "", ep['v2']['en'])])
story2.build(E); print('interface OK', json.load(open(f'{EID}ui_times.json'))['DUR'])
