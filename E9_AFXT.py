# AFXT
# Ejercicio 9

# Solicitar el área del problema
area = input("¿En qué area es el problema? (software/hardware/red): ").lower()

# Solicitamos la gravedad del problema
gravedad = input("¿Qué tan grave es el problema? (alta/media/baja): ").lower()

# Clasificamos el ticket
if area == "software" and gravedad == "alta":
    print("Ticket: Prioridad crítica. Escalar a desarrolladores senior.")
elif area == "software" and gravedad == "media":
    print("Ticket:")
elif area == "hardware " and gravedad == "alta":
    print("Ticket: ")
elif area == "hardware" and gravedad == "media":
    print("Ticket:")
elif area == "red" and gravedad == "alta":
    print("Ticket:")
elif area == "red" and gravedad == "media":
    print("Ticket:")
else:
    print("Ticket: Prioridad normal. Programar revisión en 48 horas")