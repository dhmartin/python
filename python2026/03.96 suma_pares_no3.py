def main():
    referencia = 133
    fin = referencia * 1001

    contador = 0
    suma = 0
    for i in range(100, fin + 1, 2):
        if i % 3 != 0:
            contador += 1
            suma += i
            print("%s %d = %d" % ("+", i, suma))

    print(
        "\nLos %d pares no múltiplos de 3\n  en el rango [%d, %d]\n  suman %d"
        % (contador, 100, fin, suma)
    )


if __name__ == "__main__":
    main()
