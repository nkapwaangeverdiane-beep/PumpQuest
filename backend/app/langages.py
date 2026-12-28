def an_bn(mot):
    n = len(mot) // 2
    return mot == "a" * n + "b" * n

def palindrome(mot):
    return set(mot) <= {"a", "b"} and mot == mot[::-1]

def mot_double(mot):
    n = len(mot) // 2
    return set(mot) <= {"a", "b"} and mot[:n] == mot[n:]

def a_puis_b(mot):
    return mot == "a" * mot.count("a") + "b" * mot.count("b")

def pair_de_a(mot):
    return set(mot) <= {"a", "b"} and mot.count("a") % 2 == 0

# nom : (fonction, le langage est-il régulier ?)
LANGAGES = {
    "anbn": (an_bn, False),
    "palindromes": (palindrome, False),
    "ww": (mot_double, False),
    "a*b*": (a_puis_b, True),
    "pair_de_a": (pair_de_a, True),
}

def appartient(nom, mot):
    fonction, _ = LANGAGES[nom]
    return fonction(mot)