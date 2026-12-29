from app.score import ScoreExercice, ScorePartie, etoiles


def test_premier_essai():
    s = ScoreExercice()
    s.soumettre(None)
    assert s.points == 100
    assert etoiles(s.points) == 3

def test_meme_erreur_une_seule_fois():
    s = ScoreExercice()
    s.soumettre("ab")
    s.soumettre("ab")
    s.soumettre(None)
    assert s.points == 85
    assert s.tentatives == 3

def test_partie():
    s = ScorePartie()
    s.reussite("defenseur")
    s.erreur("adversaire", "mot trop court")
    s.erreur("adversaire", "mot trop court")
    s.victoire("defenseur")
    assert s.points == {"defenseur": 40, "adversaire": -5}