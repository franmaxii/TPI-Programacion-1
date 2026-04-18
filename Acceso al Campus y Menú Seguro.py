# --- 1. Definición de Credenciales y Variables de Control ---
USUARIO_CORRECTO = "alumno"
CLAVE_CORRECTA = "python123"

intentos_maximos = 3
intentos_realizados = 0
acceso_concedido = False

# --- 2. Sistema de Login (Máximo 3 intentos) ---
while intentos_realizados < intentos_maximos and not acceso_concedido:
    intentos_realizados += 1
    print(f"\nIntento {intentos_realizados}/{intentos_maximos}")
    
    usuario_ingresado = input("Usuario: ")
    clave_ingresada = input("Clave: ")

    if usuario_ingresado == USUARIO_CORRECTO and clave_ingresada == CLAVE_CORRECTA:
        acceso_concedido = True
        print("Acceso concedido.")
    else:
        print("Error: credenciales inválidas.")

# Verificación de bloqueo
if not acceso_concedido:
    print("\nCuenta bloqueada. Superó el límite de intentos.")
else:
    # --- 3. Menú de Acciones (Solo si el acceso fue concedido) ---
    opcion = ""
    while opcion != "4":
        print("\n--- MENÚ DEL CAMPUS ---")
        print("1) Ver estado de inscripción")
        print("2) Cambiar clave")
        print("3) Mensaje motivacional")
        print("4) Salir")
        
        opcion = input("Opción: ")

        # Validación estricta del menú
        if not opcion.isdigit():
            print("Error: ingrese un número válido.")
        elif int(opcion) < 1 or int(opcion) > 4:
            print("Error: opción fuera de rango.")
        else:
            # --- 4. Lógica de las Opciones ---
            if opcion == "1":
                print("Estado: Inscripto")
                
            elif opcion == "2":
                nueva_clave = input("Nueva clave (mínimo 6 caracteres): ")
                # Validación de longitud
                if len(nueva_clave) < 6:
                    print("Error: la clave debe tener al menos 6 caracteres.")
                else:
                    confirmacion = input("Confirme su nueva clave: ")
                    if nueva_clave == confirmacion:
                        CLAVE_CORRECTA = nueva_clave
                        print("Clave cambiada con éxito.")
                    else:
                        print("Error: las claves no coinciden.")
                        
            elif opcion == "3":
                print("Mensaje: 'El éxito es la suma de pequeños esfuerzos repetidos día tras día.'")
                
            elif opcion == "4":
                print("Cerrando sesión. ¡Hasta luego!")