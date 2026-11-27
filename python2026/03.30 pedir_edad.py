fin = False
while not fin:
    try:
        respuesta = input("Dime tu \033[1;34medad\033[0m: ")
        edad = int(respuesta)
        línea = "Tienes {} años".format(edad)
        print(línea)
        edad = int(edad) + 1
        respuesta = "…y el año que viene tendrás {}".format(edad)
        print(respuesta)
        fin = True
    except ValueError:
        print("No es un número entero", end="\n\n")
