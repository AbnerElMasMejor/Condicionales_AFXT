# AFXT
# Ejercicio 6

# Preguntar al usuario si la computadora enciende
enciende = input("¿La computadora enciende? (si/no)")
# Preguntar si escucha pitidos al encender
pitido = input("¿Se escuchan pitidos? (si/no)")
# Preguntar si el monitor muestra imagen
imagen = input("¿El monitor muestra imagen? (si/no)")

# A base de las respuestas evaluar

# Si la computadora no enciende
if enciende == "no":
    print("Diagnóstico: Verificar la conexion electrica o la fuente de poder")
    # Si enciende
else:
    if pitido == "si":
        print("Diagnostico: Problema de hardware (Memoria RAM, tarjeta madre)")
    else:
        # Si hay imagen
        if imagen == "no":
            print("Diagnóstico: Revisar conexion del monitor o tarjeta de video")
        else:
            print("Diagnóstico: La computadora parece encender correctamente")