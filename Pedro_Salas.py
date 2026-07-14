# ==========================================
# Funciones del programa
# ==========================================

def leer_opcion():
    while True:
        try:
            opcion = int(input("Ingrese opción: "))
            if 1 <= opcion <= 6:
                return opcion
            else:
                print("Debe seleccionar una opción válida")
        except ValueError:
            print("Debe seleccionar una opción válida")

def unidades_categoria(productos, stock, categoria):
    total = 0
    cat_buscada = categoria.strip().lower()
    
    for cod, datos in productos.items():
        cat_producto = datos[1].strip().lower()
        if cat_producto == cat_buscada:
            if cod in stock:
                total += stock[cod][1]
                
    print(f"El total de unidades disponibles es: {total}")

def busqueda_precio(productos, stock, p_min, p_max):
    encontrados = []
    
    for cod, datos_stock in stock.items():
        precio = datos_stock[0]
        unidades = datos_stock[1]
        
        if p_min <= precio <= p_max and unidades > 0:
            if cod in productos:
                nombre = productos[cod][0]
                encontrados.append(f"{nombre}--{cod}")
                
    if encontrados:
        encontrados.sort()
        print(f"Los productos encontrados son: {encontrados}")
    else:
        print("No hay productos en ese rango de precios.")

def buscar_codigo(diccionario, codigo):
    codigo_upper = codigo.strip().upper()
    for k in diccionario.keys():
        if k.upper() == codigo_upper:
            return True
    return False

def obtener_codigo_real(diccionario, codigo):
    # Función auxiliar para obtener la clave exacta respetando mayúsculas/minúsculas originales
    codigo_upper = codigo.strip().upper()
    for k in diccionario.keys():
        if k.upper() == codigo_upper:
            return k
    return codigo

def actualizar_precio(stock, codigo, nuevo_precio):
    if buscar_codigo(stock, codigo):
        cod_real = obtener_codigo_real(stock, codigo)
        stock[cod_real][0] = nuevo_precio
        return True
    return False

# ----- Funciones de validación para Opción 4 -----
def val_codigo(codigo, productos):
    if not codigo or codigo.isspace():
        return False
    if buscar_codigo(productos, codigo):
        return False
    return True

def val_texto(texto):
    if not texto or texto.isspace():
        return False
    return True

def val_peso(peso):
    try:
        return float(peso) > 0
    except ValueError:
        return False

def val_booleano_sn(valor):
    return valor.strip().lower() in ['s', 'n']

def val_precio(precio):
    try:
        p = int(precio)
        return p > 0
    except ValueError:
        return False

def val_unidades(unidades):
    try:
        u = int(unidades)
        return u >= 0
    except ValueError:
        return False

def agregar_producto(productos, stock, codigo, nombre, categoria, marca, peso_kg, es_importado, es_para_cachorro, precio, unidades):
    if buscar_codigo(productos, codigo):
        return False
    
    # Formatear código en mayúscula
    cod = codigo.strip().upper()
    val_importado = True if es_importado.strip().lower() == 's' else False
    val_cachorro = True if es_para_cachorro.strip().lower() == 's' else False
    
    productos[cod] = [nombre.strip(), categoria.strip(), marca.strip(), float(peso_kg), val_importado, val_cachorro]
    stock[cod] = [int(precio), int(unidades)]
    return True

def eliminar_producto(productos, stock, codigo):
    if buscar_codigo(productos, codigo):
        cod_real = obtener_codigo_real(productos, codigo)
        del productos[cod_real]
        if cod_real in stock:
            del stock[cod_real]
        return True
    return False


# ==========================================
# Programa Principal
# ==========================================

def main():
    # 1. Diccionarios iniciales
    productos = {
        'M001': ['Alimento Premium', 'comida', 'DogPlus', 10, True, False],
        'M002': ['Arena Aglomerante', 'higiene', 'CatClean', 8, False, False],
        'M003': ['Snack Dental', 'snack', 'BiteJoy', 1, True, True],
        'M004': ['Shampoo Suave', 'higiene', 'PetCare', 0.5, False, True],
        'M005': ['Correa Nylon', 'accesorio', 'WalkPro', 0.3, True, False],
        'M006': ['Cama Mediana', 'accesorio', 'CozyPet', 2, False, False]
    }
    
    stock = {
        'M001': [32990, 12],
        'M002': [9990, 0],
        'M003': [5490, 25],
        'M004': [7990, 5],
        'M005': [11990, 7],
        'M006': [24990, 3]
    }

    while True:
        print("\n========== MENÚ PRINCIPAL ==========")
        print("1. Unidades por categoría")
        print("2. Búsqueda de productos por rango de precio")
        print("3. Actualizar precio de producto")
        print("4. Agregar producto")
        print("5. Eliminar producto")
        print("6. Salir")
        print("=====================================")
        
        opcion = leer_opcion()
        
        if opcion == 1:
            categoria = input("Ingrese categoría a consultar: ")
            unidades_categoria(productos, stock, categoria)
            
        elif opcion == 2:
            while True:
                try:
                    p_min_str = input("Ingrese precio mínimo: ")
                    p_min = int(p_min_str)
                    p_max_str = input("Ingrese precio máximo: ")
                    p_max = int(p_max_str)
                    
                    if p_min >= 0 and p_min <= p_max:
                        busqueda_precio(productos, stock, p_min, p_max)
                        break
                    else:
                        print("Valores fuera de rango (mínimo debe ser >= 0 y menor o igual al máximo).")
                except ValueError:
                    print("Debe ingresar valores enteros")
                    
        elif opcion == 3:
            continuar = 's'
            while continuar.lower() == 's':
                codigo = input("Ingrese código del producto: ")
                try:
                    nuevo_precio = int(input("Ingrese nuevo precio: "))
                    if nuevo_precio > 0:
                        exito = actualizar_precio(stock, codigo, nuevo_precio)
                        if exito:
                            print("Precio actualizado")
                        else:
                            print("El código no existe")
                    else:
                        print("El precio debe ser mayor a cero.")
                except ValueError:
                    print("El precio debe ser un número entero.")
                
                continuar = input("¿Desea actualizar otro precio (s/n)?: ")
                
        elif opcion == 4:
            codigo = input("Ingrese código del producto: ")
            if not val_codigo(codigo, productos):
                print("Error: El código es inválido o ya existe.")
                continue
                
            nombre = input("Ingrese nombre: ")
            if not val_texto(nombre):
                print("Error: El nombre no puede estar vacío.")
                continue
                
            categoria = input("Ingrese categoría: ")
            if not val_texto(categoria):
                print("Error: La categoría no puede estar vacía.")
                continue
                
            marca = input("Ingrese marca: ")
            if not val_texto(marca):
                print("Error: La marca no puede estar vacía.")
                continue
                
            peso = input("Ingrese peso (kg): ")
            if not val_peso(peso):
                print("Error: El peso debe ser un número mayor a cero.")
                continue
                
            es_imp = input("¿Es importado? (s/n): ")
            if not val_booleano_sn(es_imp):
                print("Error: Debe ingresar 's' o 'n'.")
                continue
                
            es_cachorro = input("¿Es para cachorro? (s/n): ")
            if not val_booleano_sn(es_cachorro):
                print("Error: Debe ingresar 's' o 'n'.")
                continue
                
            precio = input("Ingrese precio: ")
            if not val_precio(precio):
                print("Error: El precio debe ser un número entero mayor a cero.")
                continue
                
            unidades = input("Ingrese unidades: ")
            if not val_unidades(unidades):
                print("Error: Las unidades deben ser un número entero mayor o igual a cero.")
                continue
            
            exito = agregar_producto(productos, stock, codigo, nombre, categoria, marca, peso, es_imp, es_cachorro, precio, unidades)
            if exito:
                print("Producto agregado")
            else:
                print("El código ya existe")
                
        elif opcion == 5:
            codigo = input("Ingrese código del producto: ")
            exito = eliminar_producto(productos, stock, codigo)
            if exito:
                print("Producto eliminado")
            else:
                print("El código no existe")
                
        elif opcion == 6:
            print("Programa finalizado.")
            break

# Ejecutar el programa principal
if __name__ == "__main__":
    main()