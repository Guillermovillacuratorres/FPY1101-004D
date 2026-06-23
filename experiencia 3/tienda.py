lista_productos = []


def valida_stock(posicion:int, cantidad_solicitada:int,par_lista_producto) -> bool:
    #                   11                      <           11
    if par_lista_producto[posicion]["cantidad_producto"] < cantidad_solicitada:
        return False
    else:
        return True
    

def descontar_stock(posicion:int, cantidad_descontar:int,par_lista_producto):
    par_lista_producto[posicion]["cantidad_producto"] -= cantidad_descontar
    print("Stock descontado!")


def crear_venta(posicion:int, cantida_vender:int):
    if valida_stock(posicion,cantida_vender,lista_productos) == True:
        descontar_stock(posicion,cantida_vender,lista_productos)
        print("Venta realizada correctamente!")
    else:
        print("No hay stock disponible.")





def actualizar_producto(posicion:int,nombreProducto:str,precioProducto:int,cantidadProducto:int,marcaProducto:str,par_lista_producto:list):
    par_lista_producto[posicion]["nombre_producto"] = nombreProducto
    par_lista_producto[posicion]["precio_producto"] = precioProducto
    par_lista_producto[posicion]["cantidad_producto"] = cantidadProducto
    par_lista_producto[posicion]["marca_producto"] = marcaProducto
    print("Producto actualizado correctamente!!!")


def mostrar_productos(par_lista_producto:list):
    if len(par_lista_producto) == 0:
        print("No hay productos registrados.")
    else:
        for i in par_lista_producto:
            print(f"NOMBRE: {i["nombre_producto"]}  - PRECIO: ${i["precio_producto"]}  - CANTIDAD: {i["cantidad_producto"]}")


def eliminar_producto(posicion_producto:int, par_lista_producto:list):
    par_lista_producto.pop(posicion_producto)
    print("producto eliminado corrrectamente")

def buscar_producto(iDproducto:int,par_lista_producto) -> int | None:
    contador = 0
    for i in par_lista_producto:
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

def agregar_producto(idProducto:int,nombreProducto:str,precioProducto:int,cantidadProducto:int,marcaProducto:str,par_lista_producto:list):
    diccionario = {
        "id_producto":idProducto,
        "nombre_producto":nombreProducto,
        "precio_producto":precioProducto,
        "cantidad_producto":cantidadProducto,
        "marca_producto":marcaProducto
    }
    par_lista_producto.append(diccionario)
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
            agregar_producto(id_producto,nombre_producto,precio_producto,cantidad_producto,marca_producto,lista_productos)
        elif opcion == 2:
            mostrar_productos(lista_productos)
        elif opcion == 3:
            id_producto = valida_enteros_positivos("ingrese el id del producto que desea eliminar: ")
            producto_encontado = buscar_producto(id_producto,lista_productos)
            if producto_encontado == None:
                print("no se encontro el producto")
            else:
                eliminar_producto(producto_encontado,lista_productos)

        elif opcion == 4:
            id_producto = valida_enteros_positivos("Ingrese el id del producto a eliminar: ")
            producto_buscar = buscar_producto(id_producto,lista_productos)
            if producto_buscar != None:
                nombre_producto = validar_strings("Ingresa el nombre del producto: ")
                precio_producto = valida_enteros_positivos("Ingresa el precio del producto: ")
                cantidad_producto = valida_enteros_positivos("Ingresa la cantidad del producto: ")
                marca_producto = validar_strings("Ingresa la marca del producto: ")
                actualizar_producto(producto_buscar,nombre_producto,precio_producto,cantidad_producto,marca_producto,lista_productos)
            else:
                print("Producto no encontrado!!")
        
        elif opcion == 5:
            id_producto = valida_enteros_positivos("Ingrese el id del producto a vender: ")
            producto_buscar = buscar_producto(id_producto,lista_productos)
            if producto_buscar != None:
                cantidad_producto_vender = valida_enteros_positivos("Ingrese la cantidad de productos a vender: ")
                crear_venta(producto_buscar,cantidad_producto_vender)
            else:
                print("Producto no encontrado. ")

                
        elif opcion == 6:
            print("Saliendo de la app.")
            break


menu()
