[]                                  # Lista vacía
[1, 2.0, '3', 'cuatro']             # Lista con elementos de diferentes tipos
lista = []                          # Variable con una lista vacía
lista = [1, 2.0, '3', 'cuatro']     # Variable con una lista heterogénea

lista.append(3 + 2)                 # Agrega el número 5 a la lista
lista.extend([6, 7, 8, 9, 10])      # Agrega otra lista
lista.extend(['f', 'i', 'n'])       # Agrega 'f', 'i', 'n' a la lista
lista.insert(0, 'Ejemplo lista_0')  # Agrega 'Ejemplo lista_0' en la posición 0
lista                               # Resultado, muestra la lista completa
print(lista)                        # Muestra la lista en la consola
print(*lista, sep='-')              # Muestra los elementos de la lista

lista[3]                            # Lista con el elemento de la posición 3
lista[1:3+1]                        # Lista con los elementos 1 a 3
lista[:3]                           # Lista con los elementos 0 a 2
lista[3:]                           # Lista con los elementos desde 3 al final
lista[-1]                           # Lista con el último elemento
lista[-3:]                          # Lista con los últimos 3 elementos

lista[0] = 'Lista0'                 # Cambia el elemento 0
lista[-6:] = ['FIN', '***']         # Cambia los 6 últimos por 'FIN' y '***'
lista[-2:] = 'FIN'                  # Cambia los 2 últimos por 'F' y 'I' y 'N'

del (lista[5:-3])                   # Elimina del 5 hasta 4 por el final

id(lista)                           # Muestra el id de la lista
lista2 = lista                      # Crea lista2 que apunta a la misma lista
lista3 = lista.copy()               # Crea lista3 con una copia de la lista
lista4 = lista[:]                   # Crea con otra copia de la lista

# Crea una variable superlista con las listas creadas
superlista = [lista, lista2, lista3, lista4]

for lista in superlista:                    # Itera sobre cada lista en superlista
    print('%s → %d' % (lista, id(lista)))   # Muestra el id de cada lista

del (lista[0])                       # Elimina el primer elemento de la lista
f = lista.pop(-3)                   # Saca el antepenúltimo elemento
i = lista.pop(-2)                   # Saca el penúltimo elemento
n = lista.pop()                     # Saca el último elemento
texto = "".join([f, i, n])          # Crea una cadena de texto con ellos
print("«%s»" % texto)               # Muestra el texto entrecomillado

for letra in texto:                 # Itera sobre cada letra del texto
    print('\t%s' % (letra))         # Muestra cada letra, con sangrado
