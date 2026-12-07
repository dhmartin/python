# https://docs.python.org/es/3/builtins/stdtypes.html#mutable-sequence-types

import copy                         # Importa el módulo copy
import random

[]                                  # Lista vacía
[1, 2.0, '3', 'cuatro']             # Lista con elementos de diferentes tipos
lista = []                          # Variable con una lista vacía
lista = [1, 2.0, '3', 'cuatro']     # Variable con una lista heterogénea

len(lista)                          # Longitud de la lista

lista.append(3 + 2)                 # Agrega el número 5 a la lista
lista.extend([6, 7, 8, 9, 10])      # Agrega los elementos de otra lista
lista.extend('fin')                 # Agrega 'f', 'i', 'n' a la lista
lista.insert(0, 'Ejemplo lista_0')  # Agrega 'Ejemplo lista_0' en la posición 0
lista                               # Resultado, muestra la lista completa
print(lista)                        # Muestra la lista en la consola
print(*lista, sep='-')              # Muestra los elementos de la lista

lista[3]                            # Cuarto elemento, posición 3
lista[1:3+1]                        # Lista con los elementos 1 a 3
lista[:3]                           # Lista con los elementos 0 a 2
lista[3:]                           # Lista con los elementos desde 3 al final
lista[-1]                           # Último elemento
lista[-3:]                          # Lista con los últimos 3 elementos

lista[0] = 'Lista0'                 # Cambia el primer elemento, posición 0
lista[-6:] = ['FIN', '***']         # Cambia los 6 últimos por 'FIN' y '***'
lista[-2] = 'fin'                   # Cambia el penúltimo elemento por 'fin'
lista[-2:] = 'FIN'                  # Cambia los 2 últimos por 'F' y 'I' y 'N'

del (lista[5:-3])                   # Elimina del 5 hasta 4 por el final

id(lista)                           # Muestra el id de la lista
lista2 = lista                      # Crea lista2 que apunta a la misma lista
lista3 = lista.copy()               # Crea lista3 con una copia de la lista
lista4 = lista[:]                   # Crea lista4 con otra copia de la lista
lista5 = copy.deepcopy(lista)       # Crea lista5 con una copia del contenido

# Crea una variable superlista con las listas creadas
superlista = [lista, lista2, lista3, lista4, lista5]

pos = 4
# Itera sobre cada lista en superlista
for lista in superlista:
    # Muestra el id de cada lista
    print('%s → %d' % (lista, id(lista)))
    # Muestra el id de los quintos elementos de cada lista
    print('\tElemento %d: %s → %d' % (pos, lista[pos], id(lista[pos])))

del lista[0]                        # Elimina el primer elemento de la lista
lista.remove('cuatro')              # Busca y elimina el primer 'cuatro'
f = lista.pop(-3)                   # Saca el antepenúltimo elemento
i = lista.pop(-2)                   # Saca el penúltimo elemento
n = lista.pop()                     # Saca el último elemento
texto = ''.join([f, i, n])          # Crea una cadena de texto con ellos
print('«%s»' % texto)               # Muestra el texto entrecomillado

for letra in texto:                 # Itera sobre cada letra del texto
    print('\t%s' % (letra))         # Muestra cada letra, con sangrado

lista6 = list(range(10, 0, -1))     # Crea una lista del rango 10 a 1
lista7 = sorted(lista6)             # Ordena la lista sin modificarla
lista6.sort()                       # Ordena la lista modificándola
lista8 = sorted(lista6, reverse=True)  # Ordena la lista de forma descendente
lista8.reverse()                    # Invierte el orden de la lista

buscado = '3'
if buscado in lista:                # Comprueba si '3' está en la lista
    pos = lista.index(buscado)      # Posición del primer 3
    num = lista.count(buscado)      # Número de veces que aparece el 3
    formato = '«%s» está en la lista %s,\nposición %d y aparece %d veces'
    print(formato % (buscado, lista, pos, num))
else:
    print('«%s» no está en la lista' % buscado)


list(range(-10, 10+1))              # Lista con datos de un rango
[*range(-10, 10+1)]                 # Lista con datos de un rango
[n for n in range(-10, 10)]         # Lista de un rango, por comprensión

# Listas por comprensión transformando rango
['«%+05d»' % n for n in range(-20, 20)]
sorteo = [random.randint(-10, 10) for n in range(30)]

# Ordenaciones e inversiones. Funciones y métodos.
sorted(sorteo)
sorted(sorteo, reverse=True)
sorteo.reverse()
sorteo.sort()
sorteo.sort(reverse=True)

# Ejercicio: Tabla de multiplicar con funciones y listas
#  - Función que devuelve lista con la tabla de multiplicar de un número
#  - Función que muestra una lista de textos numerada en el margen izquierdo
