from app.automate import AFD


def afd_pair_de_a():
    return AFD(
        etats={"q0", "q1"}, # q0= pair, q1= impair
        alphabet={"a", "b"},
        initiale="q0",
        finaux={"q0"},
        transitions={
            ("q0", "a"): "q1",
            ("q0", "b"): "q0",
            ("q1", "a"): "q0",
            ("q1", "b"): "q1",
        },
    )
    
def test_accepte():
    afd = afd_pair_de_a()
    assert afd.accepte("")
    assert afd.accepte("aa")
    assert afd.accepte("abba")
    assert not afd.accepte("ab")
    assert not afd.accepte("bab")
    
def test_est_complet():
    partiel= AFD ({"q0", "q1"}, {"a", "b"}, "q0", {"q0"}, {("q0", "a"): "q1", ("q0", "b"): "q0", ("q1", "a"): "q0", ("q1", "b"): "q1"})
    assert not partiel.est_complet()
    complet= partiel.completer()
    assert complet.est_complet()
    assert not complet.accepte("b")
    assert complet.accepte("aaa")