import lib.smrlib as smrlib         # Importa el módulo smrlib.py

from lib.smrlib import print_err    # Importa print_err() de smrlib
from lib.smrlib import print_title  # Importa print_title() de smrlib


def main():
    '''
    Muestra una tabla de multiplicar.

    Muestra la tabla de multiplicar del número indicado por el usuario. Solicita
    al usuario un número entre 0 y 20 —ambos inclusive— y escribe en consola la
    tabla de multiplicar clasica del número, multiplicándolo por todos los valores
    entre 0 y 10. En caso de que la entrada del usuario no sea válida se repite
    la pregunta hasta obtener una respuesta válida.
    '''

    print_title('Tabla de multiplicar')

    número = None
    while número is None:
        try:
            línea_entrada = input('Escriba un número: ')
            número = int(línea_entrada)

            if número < 0 or número > 20:
                print_err('Entrada no válida. Debe ser un número entre 0 y 20.')
                número = None
        except ValueError:
            print_err('Entrada no válida. Debe ser un número entero.')

    texto_tabla = smrlib.tabla_multiplicar(número)
    smrlib.listar_textos(texto_tabla)


if __name__ == '__main__':
    main()
