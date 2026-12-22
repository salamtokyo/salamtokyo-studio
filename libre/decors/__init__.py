"""Un décor = decors/<nom>.json (places, caméras, comptoir) + decors/<nom>.js (la 3D). Il suffit d'ajouter les deux fichiers."""
import json, pathlib
DECORS = {f.stem: json.loads(f.read_text()) for f in sorted(pathlib.Path(__file__).parent.glob('*.json'))}
