def main():
    try:
        respuesta = input('Dime un número: ')
        número = int(respuesta)

        doble = 2 * número
        salida = 'El doble de %d es %d' % (número, doble)
        print(salida)
    except ValueError:
        print('Lo siento, no puedo calcular el doble')


if __name__ == '__main__':
    main()
