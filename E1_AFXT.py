# AFXT
# Ejercicio 1

# Solicitamos la temperatura al usuario
temp = float(input("Ingrese la temperactura actual en grados Celsius:"))

if temp > 35:
    print("Alerta: Calor extremo")
elif temp >= 26:
    print("Hace calor")
elif temp >= 16:
    print("Clima agradable")
elif temp >= 6:
    print("Hace frio")
else:
    print("Alerta: Frio extremo")