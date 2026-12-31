import json
from pathlib import Path

from app.score import ScoreExercice

FICHIER= Path(__file__).parent / "progression.json"  

def lire(fichier= FICHIER):
    if not fichier.exists():
        return {}
    return json.loads(fichier.read_text(encoding="utf-8"))

def charger_score(pseudo, exo_id, fichier= FICHIER):
    score= ScoreExercice()
    d= lire(fichier).get(pseudo, {}).get(str(exo_id))
    
    if d:
        score.tentatives= d["tentatives"]
        score.erreurs= set(d["erreurs"])
        score.points= d["points"]   
    return score
    
def sauve_score(pseudo, exo_id, score, fichier= FICHIER):
    donnees= lire(fichier)
    donnees.setdefault(pseudo, {})[str(exo_id)]= {
        "tentatives": score.tentatives,
        "erreurs": list(score.erreurs),
        "points": score.points,
    }
    teste= json.dumps(donnees,ensure_ascii=False, indent=2)
    fichier.write_text(teste, encoding="utf-8")
    

def est_debloque(pseudo, exo_id, fichier= FICHIER):
    if exo_id == 1:
        return True
    return charger_score(pseudo, exo_id - 1, fichier).points > 0