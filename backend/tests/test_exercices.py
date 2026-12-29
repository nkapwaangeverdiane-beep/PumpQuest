import json
from pathlib import Path

from app.automate import depuis_json

FICHIER = Path(__file__).parent.parent / "app" / "exercices.json"


def test_les_15_exercices():
    exercices = json.loads(FICHIER.read_text(encoding="utf-8"))
    assert len(exercices) == 15
    for exo in exercices:
        afd = depuis_json(exo, exo["alphabet"])
        for mot in exo["acceptes"]:
            assert afd.accepte(mot), (exo["id"], mot)
        for mot in exo["refuses"]:
            assert not afd.accepte(mot), (exo["id"], mot)
