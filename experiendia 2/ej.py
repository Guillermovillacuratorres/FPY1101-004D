acumulador_dinero_total_dia = 0
contador_clientes = 0
acumulador_productos_vendidos = 0


while True:
    print("[1] - Registrar Venta")
    print("[2] - Ver Estadísticas del Día")
    print("[3] - Salir")

    #caracter  👍
    # 1 2 3 👍
    while True:
        try:
            opc = int(input("Seleccione una opcion: "))
            if opc != 1 and opc != 2 and opc != 3:
                print("La opcion es incorrecta (1-2-3)")
            else:
                break        
        except:
            print("Solo se permiten numero enteros.")


    if opc == 1:
        contador_clientes += 1
        while True:
            try:
                cantidad_ventas = int(input("Ingrese la cantidad de ventas")) 
                if cantidad_ventas <= 0:
                    print("La cantidad no puede ser menor o igual a 0")
                else:
                    break
            except Exception as e:
                print("Solo se permiten numeros enteros")
            
        acumulador_productos_vendidos += cantidad_ventas
        for i in range(cantidad_ventas):
            while True:
                try:
                    precio_producto = int(input("Ingresar el precio del producto: "))
                    if precio_producto <= 0:
                        print("el precio debe ser mayor a 0")
                    else:
                        break
                except:
                    print("Solo se permiten numeros enteros.")   

            acumulador_dinero_total_dia += precio_producto
    if opc == 2:
        print(f"El total del dinero acumulado es: {acumulador_dinero_total_dia}")
        print(f"Cantidad de productos vendidos: {acumulador_productos_vendidos}")
        try:
            promedio_gasto_cliente = acumulador_dinero_total_dia / contador_clientes
        except:
            print("!No se han registrado ventas!")
        else:
            print(f"El promedio de gasto por cliente: {promedio_gasto_cliente} ")


    if opc == 3:
        print("saliendo del programa")
        break

    