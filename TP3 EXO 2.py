# Exercice 2
import time

n = int(input("Entrez un entier n positif : "))

for i in range(n, -1, -1):
    print(i)
    time.sleep(1)

print("BOOM !")





# Exercice 2 : version while
import time

n = int(input("Entrez un entier n positif : "))

while n >= 0:
    print(n)
    time.sleep(1)
    n -= 1

print("BOOM !")
