"""
8-21

 8  9 10
11 12 13
14 15 16
17 18 19
20 21
"""


def imprimir_rango(inicio, fin, número_columnas=3):
    columna = 0
    for i in range(inicio, fin + 1):
        columna = columna % número_columnas + 1
        if columna == número_columnas:
            delimitador = "\n"
        else:
            delimitador = " "
        print("%6d" % i, end=delimitador)
    print()


def main():
    imprimir_rango(8, 21)
    print()
    imprimir_rango(1000, 1127, 10)
    print()
    imprimir_rango(50, 80, 4)


if __name__ == "__main__":
    main()
