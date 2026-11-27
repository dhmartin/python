def main():
    def pedir_numero():
        try:
            respuesta = input("Escriba un número entero: ")
            n = int(respuesta)
            if n < 0:
                raise ValueError("el número debe ser positivo.")
        except ValueError as ex:
            aviso = "\t *** Error: %s" % ex
            print(aviso, end="\n\n")
            n = pedir_numero()

        return n

    def descomponer_numero(n):
        texto = ""
        while n != 0:
            dígito = n % 10
            n //= 10

            separador = " - " if n != 0 else ""
            texto = "%s%d%s" % (separador, dígito, texto)
        print(texto)

    print()
    n = pedir_numero()
    descomponer_numero(n)


if __name__ == "__main__":
    main()
