#Exercice 1a
N = int(input("Entrez un entier naturel N : "))
somme = 0

for i in range(N + 1):
    somme += i

print("La somme des entiers de 0 à", N, "vaut :", somme)


#Exercice 1b
val = None

while val != 100:
    val = int(input("Entrez un nombre (100 pour arrêter) : "))

print("Vous avez saisi 100, fin du programme.")



# Exercice 1c
nb_inf_10 = 0
nb_entre_10_15 = 0
nb_sup_ou_egal_15 = 0

for i in range(10):
    while True:
        val = float(input(f"Entrez la valeur réelle n°{i+1} (entre 0 et 20) : "))
        if 0 <= val <= 20:
            break
        print("Erreur : la valeur doit être comprise entre 0 et 20.")

    if val < 10:
        nb_inf_10 += 1
    elif val < 15:
        nb_entre_10_15 += 1
    else:
        nb_sup_ou_egal_15 += 1

print("Nombre de valeurs < 10 :", nb_inf_10)
print("Nombre de valeurs entre 10 (inclus) et 15 (exclu) :", nb_entre_10_15)
print("Nombre de valeurs >= 15 :", nb_sup_ou_egal_15)


# Exercice 1d
X = int(input("Entrez un nombre entier positif X : "))

somme = 0
N = 0

while somme + N <= X:
    somme += N
    N += 1

N -= 1
print("Le plus grand N tel que la somme de 0 à N soit <= X est :", N)
print("Somme correspondante :", sum(range(N+1)))


