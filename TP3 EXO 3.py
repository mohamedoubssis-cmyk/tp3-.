# Exercice 3
import random

mystere = random.randint(0, 100)
essais = 0

print("J'ai choisi un nombre entre 0 et 100, à toi de deviner !")

while True:
    proposition = int(input("Votre proposition : "))
    essais += 1

    if proposition < mystere:
        print("C'est plus grand !")
    elif proposition > mystere:
        print("C'est plus petit !")
    else:
        print("Bravo ! Le nombre mystère était", mystere)
        print("Vous avez trouvé en", essais, "essai(s).")
        break

