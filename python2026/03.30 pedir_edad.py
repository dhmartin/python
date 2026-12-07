edad = None
while edad is None:
    try:
        respuesta = input('Dime tu \033[1;34medad\033[0m: ')
        edad = int(respuesta)

        if edad < 0:
            print('  *** ¡La edad debe ser un número positivo!', end='\n\n')
            edad = None
        else:
            línea = ' Tienes {} años'.format(edad)
            print(línea)
            edad = int(edad) + 1
            respuesta = ' …y el año que viene tendrás {}'.format(edad)
            print(respuesta)
    except ValueError:
        print('  *** ¡La edad debe ser un número entero!', end='\n\n')
