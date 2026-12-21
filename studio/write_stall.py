"""Idée (une phrase) -> episodes/<id>.json pour le modèle « stand du shotengai » (même mise en scène qu'EP23/EP24).
Écrit par un LLM gratuit puis relu (japonais, faits halal, règles)."""
import json, os, sys, pathlib
sys.path.insert(0, os.path.dirname(__file__)); from llm import chat_json
ROOT = pathlib.Path(__file__).resolve().parents[1]
FOODS = {
 'taiyaki': "taiyaki (gâteau en forme de poisson, pâte + anko). Risques : parfois saindoux ou alcool dans certaines pâtes/garnitures ; à vérifier avec la carte.",
 'senbei': "senbei (crackers de riz grillés). Risques : glaçage sauce soja ou mirin, qui peuvent contenir de l'alcool. Le shio-senbei (riz + sel) n'en a pas.",
 'dango': "dango (boulettes de riz gluant en brochette). Risque : la sauce mitarashi (sauce soja + sucre, parfois mirin) peut contenir de l'alcool. Les dango nature, à l'anko ou au kinako n'en ont pas.",
 'onigiri': "onigiri (boulette de riz + nori). Risques : certaines garnitures contiennent du porc (ex. porc au miso) ou un assaisonnement au mirin/saké. Shio, ume, saumon grillé ou kombu nature sont sûrs.",
}
SCHEMA = '''{
 "id": "<id>", "day": <jour>, "food": "taiyaki|senbei|dango|onigiri", "vendor": "obaachan|vendor",
 "vendor_label": "ex. DANGO GRANDMA (anglais, majuscules)", "card": "phrase|halal",
 "card_jp": ["question polie en japonais, 2 à 4 lignes courtes (≤ 12 caractères chacune)"],
 "card_jp2": ["raison en japonais, 2 à 3 lignes courtes, ex. イスラム教徒なので、/ お酒が / 食べられません。"],
 "card_en": "traduction anglaise de la question", "card_en2": "traduction anglaise de la raison",
 "cover": ["Day <jour> in Tokyo…", "ACCROCHE EN MAJUSCULES (≤ 3 mots)", "sous-accroche (≤ 4 mots)", "Shotengai"],
 "y1": {"dir": "jeu d'acteur en anglais", "en": "Yusuf, ≤ 22 mots : commence par 'Day <jour>.', voit les Japonais profiter, il veut la même chose", "fr": "...", "ar": "..."},
 "a1": {"dir": "...", "en": "Amira, ≤ 20 mots : prévient du risque halal concret (fait vrai)", "fr": "...", "ar": "..."},
 "y2": {"dir": "...", "en": "Yusuf sceptique, ≤ 10 mots", "fr": "...", "ar": "..."},
 "v1": {"ja": "le marchand lit la carte et répond en japonais naturel, ≤ 45 caractères", "en": "...", "fr": "...", "ar": "..."},
 "y3": {"dir": "...", "en": "Yusuf étonné, ≤ 6 mots", "fr": "...", "ar": "..."},
 "y4": {"dir": "happy, in clear Japanese", "ja": "Yusuf commande en japonais simple (… ください！)", "en": "..."},
 "v2": {"ja": "le marchand : 「はーい、どうぞ。」 + une courte phrase", "en": "...", "fr": "...", "ar": "..."},
 "y5": {"dir": "...", "en": "Yusuf goûte : commence par 'Bismillah…', ≤ 8 mots", "fr": "...", "ar": "..."},
 "a2": {"dir": "...", "en": "Amira conclut, ≤ 12 mots, ils profitent comme tout le monde", "fr": "...", "ar": "..."}
}'''
RULES = (ROOT / 'studio/rules.md').read_text()
SYS = ("Tu écris un Reel « Salam Tokyo » au format fixe « stand du shotengai » : des Japonais mangent et commandent, Yusuf veut goûter le stand, "
       "Amira prévient d'un risque halal précis, Yusuf est sceptique, Amira tend une carte (どうぞ), le marchand la lit et répond en japonais, "
       "Yusuf commande en japonais, le marchand répond はーい, ils goûtent et profitent.\nAliments possibles (choisis celui qui colle à l'idée) :\n"
       + "\n".join(f"- {k} : {v}" for k, v in FOODS.items()) +
       "\nCarte : 'phrase' (Phrase Card du guide, question précise) ou 'halal' (Halal Card générale : porc + alcool).\n" + RULES +
       "\nRéponds UNIQUEMENT avec un JSON valide de cette forme :\n" + SCHEMA)
REVIEW = ("Tu es relecteur japonais natif et expert halal. Corrige le JSON : japonais naturel et poli, exact ; réponse du marchand plausible et vraie ; "
          "faits halal vrais (pas d'affirmation trop sûre) ; traductions fidèles ; longueurs respectées ; aucun code promo ; pas de musique. "
          "Garde exactement la même structure et les mêmes clés. Réponds UNIQUEMENT avec le JSON.")
def main(idea, eid, day):
    ep = chat_json(SYS, f"Idée : {idea}\nid = {eid}\njour = {day}")
    ep = chat_json(REVIEW, json.dumps(ep, ensure_ascii=False), temperature=0.2)
    ep['id'] = eid; ep['day'] = int(day)
    assert ep.get('food') in FOODS, ep.get('food')
    for k in ('y1', 'a1', 'y2', 'v1', 'y3', 'y4', 'v2', 'y5', 'a2'): assert k in ep, k
    out = ROOT / 'episodes' / f'{eid}.json'; out.write_text(json.dumps(ep, ensure_ascii=False, indent=1))
    print(out)
    s = os.environ.get('GITHUB_STEP_SUMMARY')
    if s:
        with open(s, 'a') as f:
            f.write(f"## {eid} · Day {day} · {ep['food']}\n\n")
            for k in ('y1', 'a1', 'y2', 'v1', 'y3', 'y4', 'v2', 'y5', 'a2'):
                f.write(f"- **{k}** : {ep[k].get('ja', '')} {ep[k].get('en', '')}\n")
            f.write(f"\nCarte : {' '.join(ep.get('card_jp', []))}\n\nÀ corriger si besoin dans episodes/{eid}.json, puis lancer « 2. Fabriquer la vidéo ».\n")
if __name__ == '__main__': main(sys.argv[1], sys.argv[2], sys.argv[3])
