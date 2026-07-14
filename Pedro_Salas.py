



productos = {
    'M001': ['Alimento Premium', 'comida', 'DogPlus', 10, True,
False],
    'M002': ['Arena Aglomerante', 'higiene', 'CatClean', 8, False,
    False],
    'M003': ['Snack Dental', 'snack', 'BiteJoy', 1, True, True],
    'M004': ['Shampoo Suave', 'higiene', 'PetCare', 0.5, False,
    True],
    'M005': ['Correa Nylon', 'accesorio', 'WalkPro', 0.3, True,
    False],
    'M006': ['Cama Mediana', 'accesorio', 'CozyPet', 2, False,
    False],
    }

stock = {
    'M001': [32990, 12],
    'M002': [9990, 0],
    'M003': [5490, 25],
    'M004': [7990, 5],
    'M005': [11990, 7],
    'M006': [24990, 3],
}

def validar_nombreProducto(nombre):
    return len(nombre.strip()) > 0

def categoria_producto(categoria):
    return len(categoria.strip()) > 0

def marca_producto(marca):
    return len(marca.strip()) > 0    

def peso_producto(peso):
    return len(peso.strip()) > 0

def producto_importado(importado):
    return importado.tower() in ['s', 'n']

def producto_cachorros(cachorro):
    return cachorro.tower() in ['s', 'n']

def unidades_categoria(categoria):
    for categoria in productos.items():
        [1]

def leer_opcion():  
    try:
        if 1 <= opcion <= 6:
            opcion = int(input("ingrese una de las siguientes opciones: "))
        else:
            print("opcion invalida")
    except ValueError:
        print("Opcion invalida") 

opcion = 0
while opcion !=6:
    print("========== MENÚ PRINCIPAL ==========")
    print("1. Unidades por categoría")
    print("2. Búsqueda de productos por rango de precio")
    print("3. Actualizar precio de producto")
    print("4. Agregar producto")
    print("5. Eliminar producto")
    print("6. Salir")
    print("=====================================")

    leer_opcion()









if opcion == 1:
    print("ga")
    

elif opcion == 2:
    print("!")

elif opcion == 3:
    print("!")

elif opcion == 4:
    print("!")

elif opcion == 5:
    print("!")

elif opcion == 6:
    print("!")
else:
    print("gay")
    

