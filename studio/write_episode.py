"""Idée (une phrase) -> episodes/<id>.json, écrit et relu par un LLM gratuit."""
import json, os, sys, pathlib
sys.path.insert(0, os.path.dirname(__file__)); from llm import chat_json
ROOT = pathlib.Path(__file__).resolve().parents[1]
SCHEMA = '''{
 "id": "ep_xxx", "title": "titre court", "place": "lieu",
 "shots": [ {"id": "S1", "chars": ["WOMAN","MAN"], "image": "EN: description visuelle précise du plan (cadrage, décor, actions, expressions)", "motion": "EN: mouvement pendant le plan"} ],
 "lines": [ {"shot": "S1", "speaker": "WOMAN", "lang": "ja", "ja": "texte japonais prononcé", "en": "sous-titre anglais", "card": false} ]
}'''
SYS = ('Tu es le scénariste des Reels « Salam Tokyo ». Respecte strictement ces règles :\n' + (ROOT / 'studio/rules.md').read_text() +
       '\nRéponds UNIQUEMENT avec un JSON valide de cette forme :\n' + SCHEMA +
       '\nContraintes : 4 à 7 plans, 8 à 12 répliques, chaque réplique ≤ 14 mots. Pour lang="en", "ja" = traduction japonaise naturelle (affichée petit). '
       'Pour lang="ja", "en" = traduction anglaise. chars ⊂ [YUSUF, AMIRA, VENDOR, WOMAN, MAN, OBAACHAN, STUDENT].')
REVIEW = ('Tu es un relecteur japonais natif et un responsable qualité. Corrige le JSON fourni : japonais naturel, poli, correct, '
          'adapté à un marchand de Tokyo ; traductions anglaises fidèles ; règles respectées (voir ci-dessous). '
          'Renvoie UNIQUEMENT le JSON corrigé, même structure.\n' + (ROOT / 'studio/rules.md').read_text())
def main(idea, eid):
    ep = chat_json(SYS, f'Idée de l\'épisode : {idea}\nid = {eid}')
    ep = chat_json(REVIEW, json.dumps(ep, ensure_ascii=False), temperature=0.2)
    ep['id'] = eid
    out = ROOT / 'episodes' / f'{eid}.json'; out.write_text(json.dumps(ep, ensure_ascii=False, indent=1))
    print(out)
if __name__ == '__main__': main(sys.argv[1], sys.argv[2])
