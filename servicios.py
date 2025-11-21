import csv

def agregar_productos():

# Pedir nombre hasta que sea válido
    while True:
        nombre = input("Ingresa el nombre del producto: ").strip().lower()
        if nombre == "":
            print("El nombre no puede estar vacío.")
            continue
        break

# Pedir precio y validar que sea número y no negativo
    while True:
        precio = input("Ingresa el valor del producto: ").strip()
        if precio == "":
            print("El precio no se puede dejar vacío.")
            continue
        try:
            precio = float(precio)
            if precio < 0:
                print("El valor no puede ser negativo.")
                continue
            break
        except ValueError:
            print("Error: Debes ser un número, no letra.")

# Pedir cantidad y validar entero no negativo
    while True:
        cantidad = input("Ingresa la cantidad de productos: ").strip()
        if cantidad == "":
            print("Debes ingresar una cantidad.")
            continue
        try:
            cantidad = int(cantidad)
            if cantidad < 0:
                print("La cantidad no puede ser negativa.")
                continue
            break
        except ValueError:
            print("Error: Debes ingresar un número entero válido para la cantidad.")

# Guardar el producto en el inventario
    inventario[nombre] = {
        "precio": precio,
        "cantidad": cantidad
        }
    
# Diccionario donde se almacenan los productos
inventario = {}

def mostrar_inventario():
    # Si el inventario está vacío, avisar al usuario
    if not inventario:
        print("no hay productos en el inventario.")

    else:
        # Recorrer y mostrar cada producto con su número
        for i, nombre in enumerate(inventario, start=1):
            print(f"{i}.{nombre}")
            print(f"- precio: {inventario[nombre]['precio']}")
            print(f"- cantidad: {inventario[nombre]['cantidad']}")

def buscar_producto():
     # Pedir el nombre del producto a buscar
    buscar = input("Que producto deseas buscar:").lower()

 # Verificar si existe en el inventario
    if buscar in inventario:
        prod = inventario[buscar]
        print("\nProducto encontrado:")
        print(f"nombre: {buscar}")
        print(f"precio: {prod['precio']}")
        print(f"cantidad: {prod['cantidad']}")
        return prod # Devolver datos del producto
    else:
        print("Ese producto no está en el inventario.")
        return None

def actualizar_producto():

    # Verificar si hay productos en el inventario
    if not inventario:
        print("el inventario esta vacio,no puedes actualizar.")
        return
    
    # Mostrar productos disponibles
    print("Productos disponibles:")
    for producto in inventario:
        print(f"- {producto}")

# Pedir producto a actualizar
    while True:
        nombre_actual = input("Ingresa el nombre del producto que deseas actualizar: ").strip().lower()
        if nombre_actual == "":
            print("El nombre no debe estar vacío.")
            continue
        if nombre_actual not in inventario:
            print("Ese producto no existe en el inventario.")
            continue
        break

    datos_actuales = inventario[nombre_actual]

 # Cambiar nombre (opcional)
    while True:
        print("sino quieres cambiar el nombre oprime 1")
        nuevo_nombre = input("ingresa el nuevo nombre:").strip().lower()
        if nuevo_nombre == "":
            print("el nombre no debe estar vacio.")
            continue
        if nuevo_nombre == "1":
            nuevo_nombre = nombre_actual
        break

# Cambiar precio (opcional)
    while True:

        print("quieres conservar el precio oprime 1")
        nuevo_precio = input("Ingresa el nuevo valor del producto: ").strip()

        if nuevo_precio == "":
            print("El precio no puede estar vacío.")
            continue
        if nuevo_precio == "1":
            nuevo_precio = datos_actuales["precio"]
            break

        try:
            nuevo_precio = float(nuevo_precio)
            if nuevo_precio < 0:
                print("El valor no puede ser negativo.")
                continue
            break
        except ValueError:
            print("Error: Debes ser un número, no letra.")

# Cambiar cantidad (opcional)
    while True:
        print("quieres conservar la cantidad oprime 1")
        nueva_cantidad = input("Ingresa la cantidad de productos: ").strip()

        if nueva_cantidad == "":
            print("Debes ingresar una cantidad.")
            continue
        if nueva_cantidad == "1":
            nueva_cantidad = datos_actuales["cantidad"]
        try:
            nueva_cantidad = int(nueva_cantidad)
            if nueva_cantidad < 0:
                print("La cantidad no puede ser negativa.")
                continue
            break
        except ValueError:
            print("Error: Debes ingresar un número entero válido para la cantidad.")

    # Si cambió el nombre, eliminar el anterior
    if nuevo_nombre != nombre_actual:
        inventario.pop(nombre_actual) 

# Actualizar producto
    inventario[nuevo_nombre] = {
        "precio": nuevo_precio,
        "cantidad": nueva_cantidad
    }
    print(f"\nproducto {nombre_actual} actualizado correctamente.")

def eliminar_producto():

    # Verificar si hay productos
    if not inventario:
        print("El inventario está vacío. No hay productos para eliminar.")
        return
    
    # Mostrar productos disponibles
    print("productos disponibles.")
    for producto in inventario:
        print(f"-{producto}")

 # Solicitar el producto a eliminar
    while True:

        eliminar = input("nombre del producto para eliminar:").strip().lower()

        if eliminar == "":
            print("el nombre no puee estar vacio.")
            continue
        if eliminar not in inventario:
            print("ese producto no existe en el inventario.")
            continue
        break

# Eliminar del inventario
    inventario.pop(eliminar)
    print(f"producto {eliminar} eliminado correctamente.")
        
def calcular_estadisticas():

    # Verificar si hay productos
    if not inventario:
        print("no hay productos en el inventario para hacer estadisticas.")

# Sumar todas las unidades
    unidades_totales = sum(p["cantidad"] for p in inventario.values())

# Calcular el valor total del inventario
    valor_total = sum(p["precio"] * p["cantidad"] for p in inventario.values())

# Buscar el producto más caro
    producto_mas_caro = None
    precio_mas_caro = 0

    for nombre, info in inventario.items():
        if info["precio"] > precio_mas_caro:
            precio_mas_caro = info["precio"]
            producto_mas_caro = nombre

# Buscar el producto con más unidades
    producto_mayor_stock = None
    cantidad_mayor_stock = 0

    for nombre, info in inventario.items():
        if info["cantidad"] > cantidad_mayor_stock:
            cantidad_mayor_stock = info["cantidad"]
            producto_mayor_stock = nombre

 # Mostrar estadísticas
    print("\nESTADÍSTICAS DEL INVENTARIO")
    print(f"Unidades totales: {unidades_totales}")
    print(f"Valor total del inventario: ${valor_total:.2f}")
    print(f"Producto más caro: {producto_mas_caro} (${precio_mas_caro})")
    print(f"Producto con mayor stock: {producto_mayor_stock} ({cantidad_mayor_stock} unidades)")

def guardar_csv():
    # Verificar si el inventario está vacío
    if not inventario:
        print("El inventario está vacío. No se puede guardar.")
        return
    
    # Pedir nombre del archivo al usuario
    nombre_archivo = input("Ingresa el nombre del archivo CSV (sin extensión): ").strip()

    # Asegurar que termine en .csv
    if not nombre_archivo.endswith(".csv"):
        nombre_archivo += ".csv"

    # Abrir archivo en modo escritura (reemplaza contenido anterior)
    with open(nombre_archivo, mode='w', newline='', encoding='utf-8') as f:
        escritor_csv = csv.DictWriter(f, fieldnames=["nombre", "precio", "cantidad"])
        escritor_csv.writeheader()

        for nombre, datos in inventario.items():
            escritor_csv.writerow({
                "nombre": nombre,
                "precio": datos["precio"],
                "cantidad": datos["cantidad"]
            })

    print(f"Inventario guardado correctamente en '{nombre_archivo}'.")

def cargar_csv(ruta):
    errores = 0
    filas_validas = 0
    filas_invalidas = 0
    accion = ""
    
    # Manejo de excepciones
    try:
        with open(ruta, "r", encoding="utf-8") as f:
            lector = csv.reader(f)
            encabezado = next(lector)
            
            # Validar encabezado
            if encabezado != ['nombre', 'precio', 'cantidad']:
                raise ValueError("El archivo no tiene encabezado válido.")

            for fila in lector:
                if len(fila) != 3:  # Validación de 3 columnas
                    filas_invalidas += 1
                    errores += 1
                    continue
                
                nombre, precio, cantidad = fila
                
                try:
                    # Validar y convertir precio y cantidad
                    precio = float(precio)
                    cantidad = int(cantidad)
                    
                    if precio < 0 or cantidad < 0:
                        filas_invalidas += 1
                        errores += 1
                        continue
                    
                except ValueError:
                    filas_invalidas += 1
                    errores += 1
                    continue
                
                # Si llega aquí, la fila es válida
                filas_validas += 1
                
                # Preguntar al usuario si quiere sobrescribir o fusionar
                if nombre in inventario:
                    print(f"Producto {nombre} ya existe en el inventario.")
                    decision = input(f"¿Actualizar cantidad y precio de {nombre}? (S/N): ").strip().upper()
                    if decision == 'S':
                        inventario[nombre]["cantidad"] += cantidad  # Actualizar cantidad
                        inventario[nombre]["precio"] = precio  # Actualizar precio
                    else:
                        print(f"{nombre} no ha sido actualizado.")
                else:
                    inventario[nombre] = {
                        "precio": precio,
                        "cantidad": cantidad
                    }
                
    except FileNotFoundError:
        print(f"Error: El archivo '{ruta}' no se encuentra.")
        return
    except UnicodeDecodeError:
        print("Error: El archivo tiene un formato de codificación no válido.")
        return
    except ValueError as e:
        print(f"Error de valor: {e}")
        return
    except Exception as e:
        print(f"Ha ocurrido un error inesperado: {e}")
        return

    # Preguntar si se quiere sobrescribir el inventario actual
    sobrescribir = input("¿Sobrescribir inventario actual? (S/N): ").strip().upper()
    if sobrescribir == 'S':
        inventario.clear()  # Limpiar inventario
        print("Inventario reemplazado por los datos cargados.")
    else:
        print("Inventario fusionado con los datos cargados.")
    
    # Resumen de la carga
    print(f"Productos cargados: {filas_validas}")
    print(f"Filas inválidas omitidas: {filas_invalidas}")
    print(f"Acción realizada: {'Reemplazo' if sobrescribir == 'S' else 'Fusión'}")
    
    # Mostrar el inventario final (opcional)
    print("\nInventario final:")
    for nombre, datos in inventario.items():
        print(f"Producto: {nombre} | Precio: {datos['precio']} | Cantidad: {datos['cantidad']}")
