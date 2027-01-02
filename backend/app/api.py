import json
from pathlib import Path

from flask import Flask, abort, request

from app import base
from app.automate import depuis_json
from app.equivalence import contre_exemple
from app.langages import LANGAGES
from app.lemme import ErreurJeu, Partie
from app.score import ScorePartie, etoiles

app = Flask(__name__)

FICHIER_EXERCICES = Path(__file__).parent / "exercices.json"
EXERCICES = {
    e["id"]: e for e in json.loads(FICHIER_EXERCICES.read_text(encoding="utf-8"))
}
PROGRESSION = base.FICHIER
PARTIES = {}


def trouver_exercice(exo_id):
    if exo_id not in EXERCICES:
        abort(404)
    return EXERCICES[exo_id]


def sans_solution(exo):
    return {cle: exo[cle] for cle in ("id", "enonce", "alphabet")}


@app.errorhandler(ErreurJeu)
@app.errorhandler(ValueError)
@app.errorhandler(TypeError)
@app.errorhandler(KeyError)
def demande_incorrecte(erreur):
    return {"erreur": str(erreur)}, 400


@app.after_request
def autoriser_interface_web(reponse):
    reponse.headers["Access-Control-Allow-Origin"] = "*"
    reponse.headers["Access-Control-Allow-Headers"] = "Content-Type"
    return reponse


# Module 1

@app.get("/api/exercices")
def liste_exercices():
    return [sans_solution(e) for e in EXERCICES.values()]


@app.get("/api/exercices/<int:exo_id>")
def un_exercice(exo_id):
    return sans_solution(trouver_exercice(exo_id))


@app.post("/api/exercices/<int:exo_id>/soumettre")
def soumettre(exo_id):
    exo = trouver_exercice(exo_id)
    donnees = request.get_json(silent=True)
    pseudo = donnees["pseudo"]
    if not base.est_debloque(pseudo, exo_id, PROGRESSION):
        return {"erreur": "exercice verrouillé"}, 403

    eleve = depuis_json(donnees["automate"], exo["alphabet"])
    reference = depuis_json(exo, exo["alphabet"])
    mot = contre_exemple(eleve, reference)

    score = base.charger_score(pseudo, exo_id, PROGRESSION)
    score.soumettre(mot)
    base.sauve_score(pseudo, exo_id, score, PROGRESSION)
    return {
        "juste": mot is None,
        "contre_exemple": mot,
        "points": score.points,
        "etoiles": etoiles(score.points),
        "tentatives": score.tentatives,
    }


@app.get("/api/joueurs/<pseudo>/progression")
def progression(pseudo):
    resultat = []
    for exo_id in EXERCICES:
        score = base.charger_score(pseudo, exo_id, PROGRESSION)
        resultat.append({
            "id": exo_id,
            "debloque": base.est_debloque(pseudo, exo_id, PROGRESSION),
            "points": score.points,
            "etoiles": etoiles(score.points),
            "tentatives": score.tentatives,
        })
    return resultat


# Module 2

@app.get("/api/langages")
def langages():
    return list(LANGAGES)


def trouver_partie(numero):
    if numero not in PARTIES:
        abort(404)
    return PARTIES[numero]


def etat(numero):
    partie, score = PARTIES[numero]
    reponse = {
        "id": numero,
        "langage": partie.langage,
        "etape": partie.etape,
        "p": getattr(partie, "p", None),
        "mot": getattr(partie, "w", None),
        "gagnant": partie.gagnant,
        "points": score.points,
    }
    if partie.etape == "fini":
        reponse["langage_regulier"] = LANGAGES[partie.langage][1]
    return reponse


@app.post("/api/parties")
def nouvelle_partie():
    donnees = request.get_json(silent=True)
    numero = len(PARTIES) + 1
    PARTIES[numero] = (Partie(donnees["langage"]), ScorePartie())
    return etat(numero), 201


@app.get("/api/parties/<int:numero>")
def voir_partie(numero):
    trouver_partie(numero)
    return etat(numero)


@app.post("/api/parties/<int:numero>/p")
def choisir_p(numero):
    partie, score = trouver_partie(numero)
    partie.choisir_p(request.get_json(silent=True)["p"])
    score.reussite("defenseur")
    return etat(numero)


@app.post("/api/parties/<int:numero>/mot")
def proposer_mot(numero):
    partie, score = trouver_partie(numero)
    mot = request.get_json(silent=True)["mot"]
    partie.verifier_etape("mot")
    try:
        partie.proposer_mot(mot)
    except ErreurJeu as erreur:
        score.erreur("adversaire", str(erreur))
        return {"erreur": str(erreur), "points": score.points}, 400
    score.reussite("adversaire")
    return etat(numero)


@app.post("/api/parties/<int:numero>/decoupage")
def decouper(numero):
    partie, score = trouver_partie(numero)
    d = request.get_json(silent=True)
    partie.verifier_etape("decoupage")
    try:
        partie.decouper(d["x"], d["y"], d["z"])
    except ErreurJeu as erreur:
        score.erreur("defenseur", str(erreur))
        return {"erreur": str(erreur), "points": score.points}, 400
    score.reussite("defenseur")
    return etat(numero)


@app.post("/api/parties/<int:numero>/i")
def choisir_i(numero):
    partie, score = trouver_partie(numero)
    mot = partie.choisir_i(request.get_json(silent=True)["i"])
    score.reussite("adversaire")
    score.victoire(partie.gagnant)
    return {**etat(numero), "mot_pompe": mot}
