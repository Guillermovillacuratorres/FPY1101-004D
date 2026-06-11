lista_productos = []

def mostrar_productos():
    if len(lista_productos) == 0:
        print("No hay productos registrados.")
    else:
        for i in lista_productos:
            print(f"NOMBRE: {i["nombre_producto"]}  - PRECIO: ${i["precio_producto"]}")


def eliminar_producto(posicion_producto:int):
    lista_productos.pop(posicion_producto)
    print("producto eliminado corrrectamente")

def buscar_producto(iDproducto:int) -> int | None:
    contador = 0
    for i in lista_productos:
        if i['id_producto']==iDproducto:
            return contador
        contador += 1
            


def validar_strings(mensaje:str):
    while True:
        valor = input(mensaje)
        if len(valor) < 2:
            print("Valor ingresado demasiado corto. Mínimo 2 carácteres.")
        elif len(valor.replace(" ","")) == 0:
            print("No puede ingresar espacios en blanco.")
        else:
            return valor

def agregar_producto(idProducto:int,nombreProducto:str,precioProducto:int,cantidadProducto:int,marcaProducto:str):
    diccionario = {
        "id_producto":idProducto,
        "nombre_producto":nombreProducto,
        "precio_producto":precioProducto,
        "cantidad_producto":cantidadProducto,
        "marca_producto":marcaProducto
    }
    lista_productos.append(diccionario)
    print("Producto agregado correctamente.")

def valida_enteros_positivos(mensaje:str):
    while True:
        try:
            valor = int(input(mensaje))
            if valor == 0:
                print("El valor no deber ser 0.")
            elif valor < 0:
                print("El valor no debe ser negativo.")
            else:
                return valor
        except:
            print("Solo se permiten numeros.")

def menu():
    while True:
        print("1.Agregar producto")
        print("2.Mostrar productos")
        print("3.Eliminar producto")
        print("4.Editar producto")
        print("5. Crear venta")
        print("6.Salir")
        opcion = valida_enteros_positivos("Ingrese una opcion: ")
        if opcion != 1 and opcion != 2 and opcion != 3 and opcion != 4 and opcion != 5 and opcion != 6:
            print("Opcion no valida")
        elif opcion == 1:
            id_producto = valida_enteros_positivos("Ingrese el ID del producto: ")
            nombre_producto = validar_strings("Ingresa el nombre del producto: ")
            precio_producto = valida_enteros_positivos("Ingresa el precio del producto: ")
            cantidad_producto = valida_enteros_positivos("Ingresa la cantidad del producto: ")
            marca_producto = validar_strings("Ingresa la marca del producto: ")
            agregar_producto(id_producto,nombre_producto,precio_producto,cantidad_producto,marca_producto)
        elif opcion == 2:
            mostrar_productos()
        elif opcion == 3:
            id_producto = valida_enteros_positivos("ingrese el id del producto que desea eliminar: ")
            producto_encontado = buscar_producto(id_producto)
            if producto_encontado == None:
                print("no se encontro el producto")
            else:
                eliminar_producto(producto_encontado)
                



menu()
