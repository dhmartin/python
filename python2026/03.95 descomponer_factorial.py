def main():
    '''
    Calcula el factorial de un número entero y lo descompone en sus factores.
    ```
    Ejemplo:
        5! = 5 × 4 × 3 × 2 × 1 = 120
    ```
    '''
    def pedir_numero():
        try:
            respuesta = input('Escriba un número entero: ')
            n = int(respuesta)
            if n <= 0:
                raise ValueError('el número debe ser positivo')
            elif n > 20:
                raise ValueError('el número debe ser menor que 20')
        except ValueError as ex:
            aviso = '\t *** Error: %s' % ex
            print(aviso, end='\n\n')
            n = pedir_numero()

        return n

    def descomponer_factorial(n):
        texto = ''
        factorial = 1

        for factor in range(n, 0, -1):
            factorial *= factor

            separador = ' × ' if factor != n else ''
            texto = '%s%s%s' % (texto, separador, factor)
        print('\t%d! = %s = %d' % (n, texto, factorial), end='\n\n')

    print()
    n = pedir_numero()
    print()
    descomponer_factorial(n)


if __name__ == '__main__':
    main()
