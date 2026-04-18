# --- 1. Inicialización de variables (Simulando la estructura de datos) ---
# Lunes: 4 turnos
lunes1 = ""
lunes2 = ""
lunes3 = ""
lunes4 = ""

# Martes: 3 turnos
martes1 = ""
martes2 = ""
martes3 = ""

# --- 2. Validación del Operador ---
operador = input("Ingrese nombre del operador: ")
while not operador.isalpha() or operador == "":
    print("Error: Nombre inválido.")
    operador = input("Ingrese nombre del operador: ")

# --- 3. Menú Principal ---
opcion = ""
while opcion != "5":
    print(f"\n--- SISTEMA DE TURNOS | Operador: {operador} ---")
    print("1. Reservar turno")
    print("2. Cancelar turno")
    print("3. Ver agenda del día")
    print("4. Ver resumen general")
    print("5. Cerrar sistema")
    
    opcion = input("Seleccione una opción: ")
    
    if not opcion.isdigit():
        print("Error: Ingrese un número.")
        continue

    # --- OPCIÓN 1: RESERVAR ---
    if opcion == "1":
        dia = input("Elija día (1=Lunes, 2=Martes): ")
        if dia == "1" or dia == "2":
            paciente = input("Nombre del paciente: ")
            while not paciente.isalpha():
                paciente = input("Error. Ingrese nombre (solo letras): ")
            
            if dia == "1":
                # Verificar repetido y buscar lugar libre en Lunes
                if paciente in (lunes1, lunes2, lunes3, lunes4):
                    print("Error: El paciente ya tiene un turno este día.")
                elif lunes1 == "": lunes1 = paciente; print("Turno asignado en Lunes 1")
                elif lunes2 == "": lunes2 = paciente; print("Turno asignado en Lunes 2")
                elif lunes3 == "": lunes3 = paciente; print("Turno asignado en Lunes 3")
                elif lunes4 == "": lunes4 = paciente; print("Turno asignado en Lunes 4")
                else: print("Sin cupos para el Lunes.")
            else:
                # Verificar repetido y buscar lugar libre en Martes
                if paciente in (martes1, martes2, martes3):
                    print("Error: El paciente ya tiene un turno este día.")
                elif martes1 == "": martes1 = paciente; print("Turno asignado en Martes 1")
                elif martes2 == "": martes2 = paciente; print("Turno asignado en Martes 2")
                elif martes3 == "": martes3 = paciente; print("Turno asignado en Martes 3")
                else: print("Sin cupos para el Martes.")
        else:
            print("Día no válido.")

    # --- OPCIÓN 2: CANCELAR ---
    elif opcion == "2":
        dia = input("Elija día (1=Lunes, 2=Martes): ")
        paciente = input("Nombre del paciente a cancelar: ")
        
        encontrado = False
        if dia == "1":
            if lunes1 == paciente: lunes1 = ""; encontrado = True
            elif lunes2 == paciente: lunes2 = ""; encontrado = True
            elif lunes3 == paciente: lunes3 = ""; encontrado = True
            elif lunes4 == paciente: lunes4 = ""; encontrado = True
        elif dia == "2":
            if martes1 == paciente: martes1 = ""; encontrado = True
            elif martes2 == paciente: martes2 = ""; encontrado = True
            elif martes3 == paciente: martes3 = ""; encontrado = True
        
        if encontrado:
            print(f"Turno de {paciente} cancelado.")
        else:
            print("No se encontró al paciente.")

    # --- OPCIÓN 3: VER AGENDA ---
    elif opcion == "3":
        dia = input("Ver agenda de (1=Lunes, 2=Martes): ")
        if dia == "1":
            print(f"T1: {lunes1 if lunes1 != '' else '(libre)'}")
            print(f"T2: {lunes2 if lunes2 != '' else '(libre)'}")
            print(f"T3: {lunes3 if lunes3 != '' else '(libre)'}")
            print(f"T4: {lunes4 if lunes4 != '' else '(libre)'}")
        elif dia == "2":
            print(f"T1: {martes1 if martes1 != '' else '(libre)'}")
            print(f"T2: {martes2 if martes2 != '' else '(libre)'}")
            print(f"T3: {martes3 if martes3 != '' else '(libre)'}")

    # --- OPCIÓN 4: RESUMEN GENERAL ---
    elif opcion == "4":
        # Contar Lunes
        occ_lunes = 0
        if lunes1 != "": occ_lunes += 1
        if lunes2 != "": occ_lunes += 1
        if lunes3 != "": occ_lunes += 1
        if lunes4 != "": occ_lunes += 1
        
        # Contar Martes
        occ_martes = 0
        if martes1 != "": occ_martes += 1
        if martes2 != "": occ_martes += 1
        if martes3 != "": occ_martes += 1
        
        print(f"\nLunes: {occ_lunes} ocupados, {4 - occ_lunes} disponibles.")
        print(f"Martes: {occ_martes} ocupados, {3 - occ_martes} disponibles.")
        
        if occ_lunes > occ_martes:
            print("El día con más turnos es: Lunes")
        elif occ_martes > occ_lunes:
            print("El día con más turnos es: Martes")
        else:
            print("Hay empate en la cantidad de turnos.")

    elif opcion == "5":
        print("Saliendo del sistema...")