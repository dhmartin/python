def main():
    """
    Imprime una escalera de números del 10 al 1.

    Escribe cada número con tres dígitos, rellenando con ceros a la izquierda si es necesario.
    ```Ejemplo:
    010
    ---009
    ------008
    ---------007
    ------------006
    ---------------005
    ------------------004
    ---------------------003
    ------------------------002
    ---------------------------001
    ```
    """
    i = 10
    while i >= 1:
        # j = 0
        # while j < 3 * (10 - i):
        #     print("-", end="")
        #     j += 1
        print("-" * (3 * (10 - i)), end="")
        print("%03d" % i)
        i -= 1


if __name__ == "__main__":
    main()
