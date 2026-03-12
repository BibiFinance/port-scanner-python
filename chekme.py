
def calcul(a: int, b: int) -> int:
    return a + b

# Erreur de type : on donne un texte au lieu d'un nombre (Ty doit hurler)
print(calcul("10", 5))