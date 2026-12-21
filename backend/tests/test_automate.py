from app.automate import AFD

def afd_pair_de_a():
    return AFD(
        etats={"p", "i"},
        alphabet={"a", "b"},
        initiale="p",
        finaux={"p"},
        transitions={
            ("p", "a"): "i",
            ("p", "b"): "p",
            ("i", "a"): "p",
            ("i", "b"): "i",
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
    partiel= AFD ({"p"}, {"a", "b"}, "p", {"p"}, {("p", "a"): "p"})
    assert not partiel.est_complet()
    complet= partiel.completer()
    assert complet.est_complet()
    assert not complet.accepte("b")
    assert complet.accepte("aaa")