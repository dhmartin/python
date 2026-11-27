inicio = 3
fin = 41

suma = 0

i = inicio
while i < fin:
    if i % 3 == 0:
        suma += i

    i += 1

print(suma)
