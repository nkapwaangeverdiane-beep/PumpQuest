import pytest
from app.lemme import ErreurJeu, Partie


def test_adversaire_gagne():
    partie = Partie("anbn")
    partie.choisir_p(3)
    partie.proposer_mot("aaabbb")
    partie.decouper("a", "a", "abbb")
    assert partie.choisir_i(2) == "aaaabbb"
    assert partie.gagnant == "adversaire"

def test_decoupage_trop_long():
    partie = Partie("anbn")
    partie.choisir_p(3)
    partie.proposer_mot("aaabbb")
    with pytest.raises(ErreurJeu):
        partie.decouper("aaa", "b", "bb")

def test_ordre_des_etapes():
    with pytest.raises(ErreurJeu):
        Partie("anbn").proposer_mot("ab")