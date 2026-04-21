# AFXT
# Ejercicio 7

# Pedir los años de experiencia
años_exp = int(input("Ingrese sus años de experiencia en programacion:"))
# Preguntar que tipo de tecnologia prefiere trabajar
tecnologia = input("¿Qué tipo de tecnologia prefiere trabajar? (backend, fronted, fullstack): ")
# Segun la experiencia asignar un proyecto adecuado
if años_exp >= 5:
    senior = True
else:
    senior = False
# Evaluamos la tecnología y la experiencia para asignar el proyecto
if tecnologia == "backend" and senior:
    print("Proyecto asignado: Microservicios para banca digital")
elif tecnologia == "fronted" and senior:
    print("Proyecto asignado: Plataforma de ventas en tiempo real")
elif tecnologia == "fullstack" and senior:
    print("Proyecto asignado: Sistema ERP completo")
elif tecnologia == "backend" and not senior:
    print("Proyecto asignado: APIs básicas para e-commerce")
elif tecnologia == "fronted" and not senior:
    print("Proyecto asignado: Diseño de landing pages")
elif tecnologia == "fullstack" and not senior:
    print("Proyecto asignado: Módulo de autenticación de usuarios")
else:
    print("Error: Tecnologia ingresada no reconocida")
