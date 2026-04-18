# --- 1. Inicialización de Variables ---
energia = 100
tiempo = 12
cerraduras_abiertas = 0
alarma = False
codigo_parcial = ""
racha_forzar = 0  # Contador para la regla anti-spam

# --- 2. Validación del Agente ---
nombre = input("Ingrese su nombre de agente: ")
while not nombre.isalpha() or nombre == "":
    print("Error: El nombre debe contener solo letras.")
    nombre = input("Ingrese su nombre de agente: ")

print(f"\nBienvenido, Agente {nombre}. La misión comienza ahora.")

# --- 3. Bucle Principal del Juego ---
# El juego sigue mientras haya recursos, falten cerraduras y no haya bloqueo fatal
while energia > 0 and tiempo > 0 and cerraduras_abiertas < 3:
    
    # Verificación de bloqueo por alarma antes de mostrar el menú
    if alarma and tiempo <= 3:
        print("\n¡SISTEMA BLOQUEADO! La alarma activó los protocolos de seguridad.")
        break

    # Estado actual
    print("-" * 40)
    print(f"ESTADO: Energía: {energia} | Tiempo: {tiempo} | Cerraduras: {cerraduras_abiertas}/3")
    if alarma: print("⚠️ ¡ALARMA ACTIVADA! ⚠️")
    print("-" * 40)
    
    print("1. Forzar cerradura (-20 E, -2 T)")
    print("2. Hackear panel (-10 E, -3 T)")
    print("3. Descansar (+15 E, -1 T)")
    
    opcion = input("Seleccione una acción: ")
    while not opcion.isdigit() or opcion not in ["1", "2", "3"]:
        opcion = input("Error. Seleccione 1, 2 o 3: ")

    # --- LÓGICA DE LAS OPCIONES ---
    
    if opcion == "1":
        # Ejecución de costo
        energia -= 20
        tiempo -= 2
        racha_forzar += 1
        
        # Regla anti-spam
        if racha_forzar >= 3:
            print("❌ ¡La cerradura se trabó por insistencia! La alarma suena.")
            alarma = True
        else:
            # Riesgo de alarma por baja energía
            if energia < 40:
                print("⚠️ Riesgo de alarma alto por fatiga.")
                num_riesgo = input("Elija un número de seguridad (1-3): ")
                while not num_riesgo.isdigit() or num_riesgo not in ["1", "2", "3"]:
                    num_riesgo = input("Error. Elija 1, 2 o 3: ")
                
                if num_riesgo == "3":
                    alarma = True
                    print("🚨 ¡Activaste los sensores térmicos! Alarma encendida.")
            
            # Si no saltó la alarma en este paso, abre cerradura
            if not alarma:
                cerraduras_abiertas += 1
                print("✅ ¡Cerradura forzada con éxito!")

    elif opcion == "2":
        racha_forzar = 0  # Rompe la racha
        energia -= 10
        tiempo -= 3
        
        print("Hackeando...")
        for paso in range(1, 5):
            codigo_parcial += "A"
            print(f"  Procesando fragmento {paso}/4... Código actual: {codigo_parcial}")
        
        if len(codigo_parcial) >= 8 and cerraduras_abiertas < 3:
            cerraduras_abiertas += 1
            print("💻 Código completo. Una cerradura se abrió remotamente.")

    elif opcion == "3":
        racha_forzar = 0  # Rompe la racha
        tiempo -= 1
        
        recuperacion = 15
        if alarma:
            recuperacion -= 10
            print("Dormir con la alarma es difícil... recuperas menos energía.")
        
        energia += recuperacion
        if energia > 100: energia = 100
        print(f"🔋 Descanso finalizado. Energía actual: {energia}")

# --- 4. Condiciones de Fin de Juego ---
print("\n" + "="*40)
if cerraduras_abiertas == 3:
    print(f"¡VICTORIA! El Agente {nombre} ha abierto la bóveda.")
elif energia <= 0:
    print("DERROTA: Te quedaste sin energía y te desmayaste.")
elif tiempo <= 0:
    print("DERROTA: Se acabó el tiempo. Los refuerzos llegaron.")
else:
    print("DERROTA: El sistema se bloqueó permanentemente.")
print("="*40)