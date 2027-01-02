from app.automate import AFD
from app.equivalence import contre_exemple
from app.minimisation import minimiser


def test_quatre_etats_deviennent_deux():
    gros= AFD(
        {"q0", "q1", "q2", "q3"}, {"a", "b"}, "q0", {"q0", "q2"}, {
            ("q0", "a"): "q1", ("q0", "b"): "q2",
            ("q2", "a"): "q1", ("q2", "b"): "q0",
            ("q1", "a"): "q0", ("q1", "b"): "q3",
            ("q3", "a"): "q0", ("q3", "b"): "q1",
        }
    )
    petit= minimiser(gros)
    assert len(petit.etats) == 2
    assert contre_exemple(gros, petit) is None
    
    
def test_plusieurs_tours():
    afd= AFD(
        {"q0", "q1", "q2", "q3"}, {"a", "b"}, "q0", {"q3"}, {
            ("q0", "a"): "q0", ("q0", "b"): "q1",
            ("q1", "a"): "q1", ("q1", "b"): "q2",
            ("q2", "a"): "q2", ("q2", "b"): "q3",
            ("q3", "a"): "q3", ("q3", "b"): "q3",
            
        }
    )
    petit= minimiser(afd)
    assert len(petit.etats) == 4
    assert contre_exemple(afd, petit) is None