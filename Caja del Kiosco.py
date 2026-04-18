# --- 1. Entrada y Validación del Nombre ---
nombre = input("Ingrese el nombre del cliente: ")
while not nombre.isalpha() or nombre == "":
    print("Error: El nombre debe contener solo letras y no estar vacío.")
    nombre = input("Ingrese el nombre del cliente: ")

# --- 2. Entrada y Validación de Cantidad de Productos ---
cant_prod_str = input("Ingrese la cantidad de productos a comprar: ")
while not cant_prod_str.isdigit() or int(cant_prod_str) <= 0:
    print("Error: Ingrese un número entero mayor a cero.")
    cant_prod_str = input("Ingrese la cantidad de productos a comprar: ")

cantidad_productos = int(cant_prod_str)

# Variables acumuladoras
total_sin_descuento = 0
total_con_descuento = 0

# --- 3. Procesamiento de cada producto ---
for i in range(1, cantidad_productos + 1):
    print(f"\nProducto {i}:")
    
    # Validación de Precio
    precio_str = input(f"  Precio del producto {i}: ")
    while not precio_str.isdigit():
        print("  Error: El precio debe ser un número entero.")
        precio_str = input(f"  Precio del producto {i}: ")
    
    precio = int(precio_str)
    
    # Validación de Descuento
    tiene_desc = input("  ¿Tiene descuento? (S/N): ").lower()
    while tiene_desc not in ['s', 'n']:
        print("  Error: Responda con 'S' o 'N'.")
        tiene_desc = input("  ¿Tiene descuento? (S/N): ").lower()
    
    # Lógica de cálculo
    total_sin_descuento += precio
    
    if tiene_desc == 's':
        precio_final = precio * 0.90  # Aplicamos el 10% de descuento
    else:
        precio_final = precio
        
    total_con_descuento += precio_final

# --- 4. Cálculos Finales y Salida ---
ahorro_total = total_sin_descuento - total_con_descuento
promedio = total_con_descuento / cantidad_productos

print("-" * 30)
print(f"Cliente: {nombre}")
print(f"Cantidad de productos: {cantidad_productos}")
print("-" * 30)
print(f"Total sin descuentos: ${total_sin_descuento}")
print(f"Total con descuentos: ${total_con_descuento:.2f}")
print(f"Ahorro: ${ahorro_total:.2f}")
print(f"Promedio por producto: ${promedio:.2f}")