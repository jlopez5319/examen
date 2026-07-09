productos = {
    'M001': ['Alimento Premium', 'comida', 'DogPlus', 10, True, False],
    'M002': ['Arena Aglomerante', 'higiene', 'CatClean', 8, False, False],
    'M003': ['Snack Dental', 'snack', 'BiteJoy', 1, True, True],
    'M004': ['Shampoo Suave', 'higiene', 'PetCare', 0.5, False, True],
    'M005': ['Correa Nylon', 'accesorio', 'WalkPro', 0.3, True, False],
    'M006': ['Cama Mediana', 'accesorio', 'CozyPet', 2, False, False],

} 
stock = {
    'M001': [32990, 12],
    'M002': [9990, 0],
    'M003': [5490, 25],
    'M004': [7990, 5],
    'M005': [11990, 7],
    'M006': [24990, 3],
    }




def leer_opcion():
    op = int(input("ingrese opcion: "))
    while op < 1 or op > 6:
        print("ingrese un numero entero dentro de las opciones del menu")
        op = int(input("ingrese opcion: "))
    return (op)

def unidades_por_categoria(categoria):
    suma = 0
    categoria = categoria.lower()
    for codigo, datos in productos.items():
        if datos[1].lower() == categoria:            
            suma += stock[codigo][1]
    print(f"El total de unidades disponibles es: {suma}")
            
def busqueda_precio(pmin, pmax):
    lista_productos = []
    for codigo, datos in productos.items():
        precio = stock[codigo][0]
        if pmin <= precio and precio <= pmax and stock[codigo][1] != 0:
            lista_productos.append((productos[codigo][0]+"-"+codigo))
            lista_productos.sort()
    if len(lista_productos) == 0:
        print("No se encontraron productos en ese rango de precio.")
    else:
        print("\n")
        print("Productos encontrados:")
        for producto in lista_productos:
            print(producto)
def buscar_codigo(codigo):
    if codigo in stock:
        return True
    else:
        return False

def actualizar_precio(codigo, nuevo_precio):
    if buscar_codigo(codigo):
        stock[codigo][0] = nuevo_precio
        return True
    else:
        print("El código ingresado no existe.")
    otro = input("¿Desea intentar con otro código? (s/n): ")
    if otro.lower() == 's':
        codigo = str(input("Ingrese el código del producto: "))
        codigo = codigo.upper()
        nuevo_precio = int(input("Ingrese el nuevo precio: "))
        actualizar_precio(codigo, nuevo_precio)
    else:
        return False

#validaciones

def codigo_v(codigo):
    if codigo in productos or codigo == ' ':
        print("El código ingresado ya existe o es inválido. Intente con otro código.")
        return
    else:
        return True
def nombre_v(nombre):
    if nombre == ' ':
        print("El nombre del producto no puede estar vacío. Intente nuevamente.")
        return
    else:
        return True 
def categoria_v(categoria):
    if categoria == ' ':
        print("La categoría del producto no puede estar vacía. Intente nuevamente.")
        return
    else:
        return True 
def marca_v(marca):
    if marca == ' ':
        print("La marca del producto no puede estar vacía. Intente nuevamente.")
        return
    else:
        return True
def peso_v(peso):
    if peso < 0:
        print("El peso del producto debe ser un número positivo. Intente nuevamente.")
        return
    else:
        return True
def precio_v(precio):
    if precio < 0:
        print("El precio del producto debe ser un número positivo. Intente nuevamente.")
        return
    else:
        return True
def unidades_v(unidades):
    if unidades <= 0:
        print("La cantidad de unidades debe ser un número positivo. Intente nuevamente.")
        return
    else:
        return True
def es_importado_v(es_importado):
    es_importado = es_importado.lower()
    if es_importado not in ['s', 'n']:
        print("Debe ingresar 's' para sí o 'n' para no. Intente nuevamente.")
        return
    if es_importado == 's':
        return True
    else:
        return False
def es_para_cachorro_v(es_para_cachorro):
    es_para_cachorro = es_para_cachorro.lower()
    if es_para_cachorro not in ['s', 'n']:
        print("Debe ingresar 's' para sí o 'n' para no. Intente nuevamente.")
        return
    if es_para_cachorro == 's':
        return True
    else:
        return False





def agregar_producto(codigo, nombre, categoria, marca, peso, es_importado, es_para_cachorro, precio, unidades):
    if buscar_codigo(codigo):
        return False
    else:
        productos[codigo] = [nombre, categoria, marca, peso, es_importado, es_para_cachorro]
        stock[codigo] = [precio, unidades]

        return True

def eliminar_producto(codigo):
    if buscar_codigo(codigo):
        del productos[codigo]
        del stock[codigo]
        return True
    else:
        return False
  


while True:
    print("\n")
    print("========== MENÚ PRINCIPAL ==========")
    print("1. Unidades por categoría")
    print("2. Búsqueda de productos por rango de precio")
    print("3. Actualizar precio de producto")
    print("4. Agregar producto")
    print("5. Eliminar producto")
    print("6. Salir")


    match leer_opcion():
        case 1:
            categoria = str(input("Ingrese la categoría a consultar: "))
            unidades = unidades_por_categoria(categoria)
        case 2:
            try:
                pmin = int(input("Ingrese el precio mínimo: "))
                pmax = int(input("Ingrese el precio máximo: "))
                busqueda_precio(pmin, pmax) 
            except ValueError:
                print("debe ingresar valores enteros.")
        case 3:
            codigo = str(input("Ingrese el código del producto: "))
            codigo = codigo.upper()
            nuevo_precio = int(input("Ingrese el nuevo precio: "))
            if actualizar_precio(codigo, nuevo_precio):
                print("Precio actualizado .")
            else:
                print("El código no existe.")
        case 4:
            codigo = str(input("Ingrese el código del producto: "))
            codigo_v(codigo)
            nombre = str(input("Ingrese el nombre del producto: "))
            nombre_v(nombre)
            categoria = str(input("Ingrese la categoría del producto: "))
            categoria_v(categoria)
            marca = str(input("Ingrese la marca del producto: "))
            marca_v(marca)
            peso = float(input("Ingrese el peso del producto: "))
            peso_v(peso)
            es_importado = input("¿El producto es importado? (s/n): ")
            es_importado_v(es_importado)
            es_para_cachorro = input("¿El producto es para cachorro? (s/n): ")
            es_para_cachorro_v(es_para_cachorro)
            precio = int(input("Ingrese el precio del producto: "))
            precio_v(precio)
            unidades = int(input("Ingrese la cantidad de unidades disponibles: "))
            unidades_v(unidades)
            if codigo_v(codigo) and nombre_v(nombre) and categoria_v(categoria) and marca_v(marca) and peso_v(peso) and es_importado_v(es_importado) is not None and es_para_cachorro_v(es_para_cachorro) is not None and precio_v(precio) and unidades_v(unidades):
                agregar_producto(codigo, nombre, categoria, marca, peso, es_importado_v(es_importado), es_para_cachorro_v(es_para_cachorro), precio, unidades)
                print("Producto agregado .")
            else:
                print("El codigo ya existe.")
       
        case 5:
            eliminar = str(input("Ingrese el código del producto a eliminar: "))   
            eliminar = eliminar.upper()
            if eliminar_producto(eliminar):
                print("Producto eliminado .")
            else:
                print("El código no existe.")
            
        case 6:
            print("Programa finalizado.")
            break