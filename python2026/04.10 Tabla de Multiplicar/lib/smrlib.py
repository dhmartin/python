def tabla_multiplicar(n):
    """
    Imprime una tabla de multiplicar tradicional.

    Presenta los productos del número entero deseado
    por los valores 0 a 10 ambos inclusive, uno en cada
    línea.

    Args:
        n (int): El número entero del que se desea la tabla de multiplicar.
    Returns:
        list: Una lista de cadenas de texto, cada una representando una
        línea de la tabla de multiplicar.
    """

    lista_textos = []

    for i in range(0, 10 + 1):
        producto = n * i
        lista_textos.append("%d × % 3d = % 4d" % (n, i, producto))

    # Alternativamente, se podría definir la lista por comprensión:
    # lista_textos = ["%d × % 3d = % 4d" % (n, i, n*i) for i in range(0, 10 + 1)]

    return lista_textos


def listar_textos(lista_textos):
    """
    Imprime una lista de cadenas de texto en la salida estándar. Cada
    línea aparece numerada en el margen izquierdo con un número de línea
    y separada por un tabulador.

    Args:
        lista_textos (list): Una lista de cadenas de texto a imprimir.
    """
    print()

    i = 0
    for texto in lista_textos:
        i += 1
        print(" %03d|\t%s" % (i, texto))

    print()


def print_err(mensaje, end="\n\n", prefix="  ** "):
    """
    Imprime un mensaje de error en la salida de error estándar.

    Args:
        mensaje (str): El mensaje de error a imprimir.
    """
    print("%s%s" % (prefix, mensaje), end=end)


if __name__ == '__main__':
    raise UserWarning('Módulo no ejecutable.')
