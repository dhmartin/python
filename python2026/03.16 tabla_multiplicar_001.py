def tabla_multiplicar(n):
    i = 0
    while i <= 10:
        producto = n * i
        línea = "%d × %2d = %2d" % (n, i, producto)
        print(línea)
        i += 1


def main():
    tabla_multiplicar(7)
    print()
    tabla_multiplicar(9)


if __name__ == "__main__":
    main()
