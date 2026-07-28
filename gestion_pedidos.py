#Guarda los pedidos registrados
pedidos = []

#Inicio de sesión del sistema
def iniciar_sesion():

    while True:

        print("\n===== INICIO DE SESIÓN =====")

        usuario = input("Usuario: ")
        contraseña = input("Contraseña: ")

        if usuario == "vora" and contraseña == "1234":
            print("\nBienvenido al sistema VORA.")
            break

        else:
            print("\nUsuario o contraseña incorrectos. Intente nuevamente.")

#Registra un nuevo pedido
def registrar_pedido():

    nombre = input("Nombre del cliente: ")
    direccion = input("Dirección: ")

#Muestra productos disponibles
    print("\n===== PRODUCTOS =====")
    print("1. Pizza - $120")
    print("2. Hamburguesa - $80")
    print("3. Tacos - $60")
    print("4. Refresco - $25")

    opcion_producto = input("Seleccione un producto: ")

    if opcion_producto == "1":
        producto = "Pizza"
        precio = 120

    elif opcion_producto == "2":
        producto = "Hamburguesa"
        precio = 80

    elif opcion_producto == "3":
        producto = "Tacos"
        precio = 60

    elif opcion_producto == "4":
        producto = "Refresco"
        precio = 25

    else:
        print("Producto no válido.")
        return

    cantidad = 0

    while cantidad <= 0:

        cantidad = int(input("Cantidad: "))

        if cantidad <= 0:
            print("La cantidad debe ser mayor que 0.")

#Guarda el pedido en la lista
    pedido = [nombre, direccion, producto, precio, cantidad]

    pedidos.append(pedido)

    print("Pedido registrado correctamente.")

#Consulta los pedidos registrados
def consultar_pedidos():

    if len(pedidos) == 0:
        print("\nNo hay pedidos registrados.")

    else:
        print("\n===== PEDIDOS REGISTRADOS =====")

        for i in range(len(pedidos)):

            print("\nPedido", i + 1)
            print("Cliente:", pedidos[i][0])
            print("Dirección:", pedidos[i][1])
            print("Producto:", pedidos[i][2])
            print("Precio: $", pedidos[i][3])
            print("Cantidad:", pedidos[i][4])
            print("Subtotal: $", pedidos[i][3] * pedidos[i][4])

#Modifica un pedido
def modificar_pedido():

    if len(pedidos) == 0:
        print("\nNo hay pedidos registrados.")
        return

    nombre = input("\nIngrese el nombre del cliente: ")

    encontrado = False

    for pedido in pedidos:

        if pedido[0] == nombre:

            print("Pedido encontrado.")

            print("\n===== PRODUCTOS =====")
            print("1. Pizza - $120")
            print("2. Hamburguesa - $80")
            print("3. Tacos - $60")
            print("4. Refresco - $25")

            opcion = input("Seleccione el nuevo producto: ")

            if opcion == "1":
                pedido[2] = "Pizza"
                pedido[3] = 120

            elif opcion == "2":
                pedido[2] = "Hamburguesa"
                pedido[3] = 80

            elif opcion == "3":
                pedido[2] = "Tacos"
                pedido[3] = 60

            elif opcion == "4":
                pedido[2] = "Refresco"
                pedido[3] = 25

            else:
                print("Producto no válido.")
                return

            pedido[4] = int(input("Nueva cantidad: "))

            print("Pedido modificado correctamente.")
            encontrado = True
            break

    if encontrado == False:
        print("Pedido no encontrado.")

#Suma productos con recursividad
def total_productos_recursivo(pedidos, posicion):

    if posicion == len(pedidos):
        return 0

    return pedidos[posicion][4] + total_productos_recursivo(pedidos, posicion + 1)

#Genera el reporte 
def generar_reporte():

    print("\n===== REPORTE =====")

    if len(pedidos) == 0:
        print("No hay pedidos registrados.")

    else:

        print("Total de pedidos:", len(pedidos))

        total_productos = total_productos_recursivo(pedidos, 0)

        total_ventas = 0

        for pedido in pedidos:

            subtotal = pedido[3] * pedido[4]

            total_ventas = total_ventas + subtotal

        print("Total de productos solicitados:", total_productos)
        print("Total de ventas: $", total_ventas)

#Guarda los pedidos en un archivo de texto
def respaldar_datos():

    if len(pedidos) == 0:
        print("No hay pedidos para respaldar.")

    else:

        archivo_pedidos = open("pedidos.txt", "w")

        total_ventas = 0

        for pedido in pedidos:

            subtotal = pedido[3] * pedido[4]

            archivo_pedidos.write("Cliente: " + pedido[0] + "\n")
            archivo_pedidos.write("Direccion: " + pedido[1] + "\n")
            archivo_pedidos.write("Producto: " + pedido[2] + "\n")
            archivo_pedidos.write("Precio: $" + str(pedido[3]) + "\n")
            archivo_pedidos.write("Cantidad: " + str(pedido[4]) + "\n")
            archivo_pedidos.write("Subtotal: $" + str(subtotal) + "\n")
            archivo_pedidos.write("-------------------------\n")

            total_ventas = total_ventas + subtotal

        archivo_pedidos.write("\nTotal de ventas: $" + str(total_ventas))

        archivo_pedidos.close()

        print("Respaldo realizado correctamente.")

#Muestra el menú principal
def menu():

    while True:

        print("\n===== VORA - Sistema de Gestión de Pedidos =====")
        print("1. Registrar pedido")
        print("2. Consultar pedidos")
        print("3. Modificar pedido")
        print("4. Generar reporte")
        print("5. Respaldar datos")
        print("6. Salir")

        opcion = input("Elige una opción: ")

        if opcion == "1":
            registrar_pedido()

        elif opcion == "2":
            consultar_pedidos()

        elif opcion == "3":
            modificar_pedido()

        elif opcion == "4":
            generar_reporte()

        elif opcion == "5":
            respaldar_datos()

        elif opcion == "6":
            print("Gracias por utilizar VORA.")
            break

        else:
            print("Opción inválida.")

iniciar_sesion()
menu()