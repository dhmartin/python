def main():
    """
    Imprime una escalera de números del 1 al 10.
    ```Ejemplo:
    1
    -2
    --3
    ---4
    ----5
    -----6
    ------7
    -------8
    --------9
    ---------10
    ```
    """

    for i in range(1, 10 + 1):
        # for j in range(1, i):
        #     print("-", end="")
        print("-" * i, end="")
        print(i)


if __name__ == "__main__":
    main()
