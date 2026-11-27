"""
8-21

 8  9 10
11 12 13
14 15 16
17 18 19
20 21
"""


def imprimir_lista(valores, columnas=3):
    columna = 0
    for dato in valores:
        columna = columna % columnas + 1
        if columna == columnas:
            delimitador = "\n"
        else:
            delimitador = " "
        print("%6d" % dato, end=delimitador)
    print()


def main():
    # valores = []
    # for i in range(8, 21 + 1):
    #    valores.append(i)

    valores = list(range(8, 21 + 1))
    imprimir_lista(valores, 5)
    print()


if __name__ == "__main__":
    main()
