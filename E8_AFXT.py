# AFXT
# Ejercicio 8

# Pedir la contraseña al usuario
passw = input("Introduce la contraseña para la evaluacion: ")

# Evaluar
# La longitud de la contraseña
longitud = len(passw)

# Si contiene números
tiene_num = any(char.isdigit() for char in passw)

# Si tiene mayúsculas
tiene_mayus = any(char.isupper() for char in passw)

# Evaluar la contraseña
if longitud >= 12 and tiene_num and tiene_mayus:
    print("Contraseña Fuerte")
elif longitud >= 8 and tiene_num and tiene_mayus:
    print("Contraseña Moderada. Recomendado mejorar")
else:
    print("Contraseña Débil. Cambiar inmediatamente")

# Mostrar detalles
print("Longitud de la contraseña:", longitud)
print("¿Contiene números?:", tiene_num)
print("¿Contiene mayúsculas?:", tiene_mayus)