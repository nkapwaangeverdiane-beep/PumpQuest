from collections import deque

from app.automate import AFD 

def contre_exemple(afd1, afd2):
    """Renvoie le plus court mot accepté  par un seul ou NOn s'ils reconnaissent le même languege"""
    
    alphabet= sorted (afd1.alphabet | afd2.alphabet)
    a= AFD(afd1.etats, alphabet, afd1.initiale, afd1.finaux, afd1.transitions).completer()
    b= AFD(afd2.etats, alphabet, afd2.initiale, afd2.finaux, afd2.transitions).completer()
    
    depart= (a.initiale, b.initiale)
    vus= {depart}
    file= deque([(depart, "")])
    while file:
        (p, q), mot= file.popleft()
        if (p in a.finaux) != (q in b.finaux):
            return mot
        for lettre in alphabet:
            suivant= (a.transitions[(p, lettre)], b.transitions[(q, lettre)])
            if suivant not in vus:
                vus.add(suivant)
                file.append((suivant, mot + lettre))
    return None

def sont_equivalents(afd1, afd2):
    """Renvoie True si les deux AFD reconnaissent le même langage, False sinon"""
    return contre_exemple(afd1, afd2) is None