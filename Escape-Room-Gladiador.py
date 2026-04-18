# --- PASO 1: Configuración del Personaje ---
print("--- BIENVENIDO A LA ARENA ---")
nombre = input("Nombre del Gladiador: ")

# Validación estricta: solo letras y no vacío
while not nombre.isalpha() or nombre == "":
    print("Error: Solo se permiten letras.")
    nombre = input("Nombre del Gladiador: ")

# --- PASO 2: Inicialización de Estadísticas ---
vida_gladiador = 100        # int
vida_enemigo = 100          # int
pociones = 3                # int
ataque_pesado_base = 15     # int
ataque_enemigo = 12         # int
juego_activo = True         # boolean

print("\n=== INICIO DEL COMBATE ===")

# --- PASO 3: El Ciclo de Combate ---
while vida_gladiador > 0 and vida_enemigo > 0:
    print(f"\n{nombre} (HP: {vida_gladiador}) vs Enemigo (HP: {vida_enemigo}) | Pociones: {pociones}")
    print("Elige acción:")
    print("1. Ataque Pesado")
    print("2. Ráfaga Veloz")
    print("3. Curar")
    
    opcion = input("Opción: ")
    
    # Validación del Menú
    while not opcion.isdigit() or opcion not in ["1", "2", "3"]:
        print("Error: Ingrese un número válido (1, 2 o 3).")
        opcion = input("Opción: ")
    
    # --- Lógica de las Acciones del Jugador ---
    if opcion == "1":
        # Ataque Pesado con posibilidad de Crítico
        if vida_enemigo < 20:
            dano_final = ataque_pesado_base * 1.5  # Cálculo float
            print(f"¡GOLPE CRÍTICO! El enemigo está débil.")
        else:
            dano_final = float(ataque_pesado_base)
            
        vida_enemigo -= int(dano_final)
        print(f"¡Atacaste al enemigo por {dano_final} puntos de daño!")

    elif opcion == "2":
        print(">> ¡Inicias una ráfaga de golpes!")
        # Implementación obligatoria de bucle for
        for i in range(3):
            vida_enemigo -= 5
            print(" > Golpe conectado por 5 de daño")

    elif opcion == "3":
        if pociones > 0:
            vida_gladiador += 30
            pociones -= 1
            print(f"✨ Usaste una poción. Recuperas 30 HP. Vida actual: {vida_gladiador}")
        else:
            print("¡No quedan pociones! Pierdes el turno intentando buscar una.")

    # --- Turno del Enemigo ---
    # Solo ataca si no ha sido derrotado en este turno
    if vida_enemigo > 0:
        vida_gladiador -= ataque_enemigo
        print(f">> ¡El enemigo te atacó por {ataque_enemigo} puntos de daño!")

# --- PASO 4: Fin del Juego ---
print("\n" + "="*30)
if vida_gladiador > 0:
    print(f"¡VICTORIA! {nombre} ha ganado la batalla.")
else:
    print("DERROTA. Has caído en combate.")
print("="*30)