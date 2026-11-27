# https://docs.python.org/3/builtins/stdtypes.html
# https://www.w3schools.com/python/python_datatypes.asp
formato = "x=%-48.48s → %s (%s)"

x = "¡Hola!" ; print(formato % (x, type(x), id(x)))

x = True ; print(formato % (x, type(x), id(x)))
x = 5 ; print(formato % (x, type(x), id(x)))
x = 0.5 ; print(formato % (x, type(x), id(x)))
x = 0.05 - 50j ; print(formato % (x, type(x), id(x)))

x = b"Cinco" ; print(formato % (x, type(x), id(x)))


x = range(0, 8, 3) ; print(formato % (x, type(x), id(x)))

x = ["Pepe", "Pérez"] ; print(formato % (x, type(x), id(x)))
x += ["Pérez"] ; print(formato % (x, type(x), id(x)))

x = ("Pepe", "Pérez") ; print(formato % (x, type(x), id(x)))
x += (" A", " B") ; print(formato % (x, type(x), id(x)))

x = {"nombre": "Pepe", "apellidos": "Pérez"} ; print(formato % (x, type(x), id(x)))
