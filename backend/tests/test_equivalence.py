from app.automate import AFD
from app.equivalence import contre_exemple, sont_equivalents  # noqa: F401

from tests.test_automate import afd_pair_de_a


def afd_pair_de_a_gros():
    return AFD(
        etats={"q0", "q1", "q2", "q3"}, # q0= pair, q1= impair, q2= pair avec un a de plus, q3= impair avec un a de plus
        alphabet={"a", "b"},
        initiale="q0",
        finaux={"q0", "q2"},
        transitions={
            ("q0", "a"): "q1", ("q0", "b"): "q2",
            ("q2", "a"): "q1", ("q2", "b"): "q0",
            ("q1", "a"): "q0", ("q1", "b"): "q3",
            ("q3", "a"): "q0", ("q3", "b"): "q1",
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
    