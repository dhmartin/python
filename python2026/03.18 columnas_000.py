'''
8-21

 8  9 10
11 12 13
14 15 16
17 18 19
20 21
'''


def main():
    columna = 0
    for i in range(8, 21 + 1):
        columna = columna % 3 + 1
        if columna == 3:
            delimitador = '\n'
        else:
            delimitador = ' '
        print('%6d' % i, end=delimitador)
    print()


if __name__ == '__main__':
    main()
