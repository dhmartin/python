def tabla_multiplicar(n):
    '''
    Imprime una tabla de multiplicar tradicional.

    Presenta los productos del número entero deseado
    por los valores 0 a 10 ambos inclusive, uno en cada
    línea.
    '''
    for i in range(0, 10 + 1):
        producto = n * i
        print('% 3d × % 3d = % 4d' % (n, i, producto))
