from app.langages import appartient


def test_dedans():
    assert appartient("anbn", "aaabbb")
    assert appartient("palindromes", "abba")
    assert appartient("ww", "abab")
    assert appartient("a*b*", "aab")
    assert appartient("pair_de_a", "baab")

def test_dehors():
    assert not appartient("anbn", "aab")
    assert not appartient("palindromes", "ab")
    assert not appartient("ww", "aba")
    assert not appartient("a*b*", "aba")
    assert not appartient("pair_de_a", "ab")