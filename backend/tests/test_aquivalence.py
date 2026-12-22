from app.automate import AFD
from app.equivalence import contre_exemple, sont_equivalents
from tests.test_automate import afd_pair_de_a

def afd_pair_de_a_gros():
    return AFD(
        etats={"p", "i", "j"},
        alphabet={"a", "b"},
        initiale="p",
        finaux={"p", "p2"},
        transitions={
            ("p", "a"): "i", ("p", "b"): "p2",
            ("p2", "a"): "i", ("p2", "b"): "p",
            ("i", "a"): "p", ("i", "b"): "i2",
            ("i2", "a"): "p", ("i2", "b"): "i",
        },
    )
    
def test_meme_automate():
    assert contre_exemple(afd_pair_de_a(), afd_pair_de_a()) is None
    
def test_equivalent_mais_different():
    assert contre_exemple(afd_pair_de_a(), afd_pair_de_a_gros()) is None
    
def test_eleve_accepte_tout():
    eleve= AFD ({"s"}, {"a", "b"}, "s", {"s"}, {("s", "a"): "s", ("s", "b"): "s"})
    assert contre_exemple(afd_pair_de_a(), eleve)== "a"
    
def test_eleve_arefuse_tout():
    eleve= AFD ({"s"}, {"a", "b"}, "s", set(), {("s", "a"): "s", ("s", "b"): "s"})
    assert contre_exemple(afd_pair_de_a(), eleve)== ""
    