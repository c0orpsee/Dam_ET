# Evaluacion Final Transversal - FPY1101
# Sistema de administracion de recorridos - RutaExpress

def leer_opcion():
    while True:
        try:
            opcion = int(input("Ingrese opción: "))
        except ValueError:
            print("Debe seleccionar una opción válida")
            continue
        if opcion < 1 or opcion > 6:
            print("Debe seleccionar una opción válida")
            continue
        return opcion


def asientos_origen(origen, recorridos, venta):
    total = 0
    for codigo in recorridos:
        datos = recorridos[codigo]
        if datos[0].lower() == origen.lower():
            total = total + venta[codigo][1]
    print("El total de asientos disponibles es:", total)


def busqueda_precio(p_min, p_max, venta, recorridos):
    resultados = []
    for codigo in venta:
        precio = venta[codigo][0]
        asientos = venta[codigo][1]
        if precio >= p_min and precio <= p_max and asientos != 0:
            origen = recorridos[codigo][0]
            destino = recorridos[codigo][1]
            resultados.append(origen + "-" + destino + "--" + codigo)

    resultados.sort()

    if len(resultados) == 0:
        print("No hay recorridos en ese rango de precios.")
    else:
        print("Los recorridos encontrados son:", resultados)


def buscar_codigo(codigo, recorridos):
    for c in recorridos:
        if c == codigo:
            return True
    return False


def actualizar_precio(codigo, nuevo_precio, recorridos, venta):
    if buscar_codigo(codigo, recorridos):
        venta[codigo][0] = nuevo_precio
        return True
    else:
        return False


def eliminar_recorrido(codigo, recorridos, venta):
    if buscar_codigo(codigo, recorridos):
        del recorridos[codigo]
        del venta[codigo]
        return True
    else:
        return False


def validar_texto(dato):
    if dato.strip() == "":
        return False
    return True


def validar_codigo(codigo, recorridos, venta):
    if codigo.strip() == "":
        return False
    if codigo in recorridos or codigo in venta:
        return False
    return True


def validar_distancia(distancia):
    if distancia > 0:
        return True
    return False


def validar_tipo_bus(tipo_bus):
    if tipo_bus == "normal" or tipo_bus == "semi-cama" or tipo_bus == "cama":
        return True
    return False


def agregar_recorrido(codigo, origen, destino, distancia, tipo_bus, servicio, tiene_wifi, precio, asientos, recorridos, venta):
    if codigo in recorridos:
        return False
    recorridos[codigo] = [origen, destino, distancia, tipo_bus, servicio, tiene_wifi]
    venta[codigo] = [precio, asientos]
    return True


def main():
    recorridos = {
        'R001': ['Santiago', 'Valparaiso', 120, 'normal', 'dia', True],
        'R002': ['Santiago', 'Concepcion', 500, 'cama', 'noche', True],
        'R003': ['La Serena', 'Coquimbo', 15, 'normal', 'dia', False],
        'R004': ['Temuco', 'Valdivia', 165, 'semi-cama', 'dia', True],
        'R005': ['Iquique', 'Arica', 310, 'cama', 'noche', False],
        'R006': ['Santiago', 'Rancagua', 90, 'normal', 'dia', True]
    }

    venta = {
        'R001': [7990, 20],
        'R002': [25990, 0],
        'R003': [1990, 35],
        'R004': [12990, 8],
        'R005': [18990, 3],
        'R006': [4990, 12]
    }

    opcion = 0

    while opcion != 6:
        print()
        print("========== MENÚ PRINCIPAL ==========")
        print("1. Asientos por ciudad de origen")
        print("2. Búsqueda de recorridos por rango de precio")
        print("3. Actualizar precio de recorrido")
        print("4. Agregar recorrido")
        print("5. Eliminar recorrido")
        print("6. Salir")
        print("=====================================")

        opcion = leer_opcion()

        if opcion == 1:
            origen = input("Ingrese ciudad de origen a consultar: ")
            asientos_origen(origen, recorridos, venta)

        elif opcion == 2:
            datos_ok = False
            while not datos_ok:
                try:
                    p_min = int(input("Ingrese precio mínimo: "))
                    p_max = int(input("Ingrese precio máximo: "))
                    datos_ok = True
                except ValueError:
                    print("Debe ingresar valores enteros")

            if p_min < 0 or p_max < 0 or p_min > p_max:
                print("El rango de precios ingresado no es válido")
            else:
                busqueda_precio(p_min, p_max, venta, recorridos)

        elif opcion == 3:
            repetir = "s"
            while repetir == "s":
                codigo = input("Ingrese código del recorrido: ").strip().upper()
                try:
                    nuevo_precio = int(input("Ingrese nuevo precio: "))
                except ValueError:
                    print("El precio ingresado no es válido")
                    repetir = input("¿Desea actualizar otro precio (s/n)?: ").strip().lower()
                    continue

                if nuevo_precio <= 0:
                    print("El precio debe ser un entero positivo")
                else:
                    if actualizar_precio(codigo, nuevo_precio, recorridos, venta):
                        print("Precio actualizado")
                    else:
                        print("El código no existe")

                repetir = input("¿Desea actualizar otro precio (s/n)?: ").strip().lower()

        elif opcion == 4:
            origen = input("Ingrese origen: ")
            destino = input("Ingrese destino: ")

            try:
                distancia = int(input("Ingrese distancia (km): "))
            except ValueError:
                distancia = 0

            # el resto de los datos se generan automaticamente
            codigo = "R" + str(len(recorridos) + 1).zfill(3)
            while codigo in recorridos:
                codigo = "R" + str(int(codigo[1:]) + 1).zfill(3)

            tipo_bus = "normal"
            servicio = "dia"
            tiene_wifi = False
            precio = 0
            asientos = 0

            if not validar_texto(origen):
                print("El origen no es válido")
            elif not validar_texto(destino):
                print("El destino no es válido")
            elif not validar_distancia(distancia):
                print("La distancia no es válida")
            else:
                if agregar_recorrido(codigo, origen, destino, distancia, tipo_bus, servicio, tiene_wifi, precio, asientos, recorridos, venta):
                    print("Recorrido agregado")
                else:
                    print("El código ya existe")

        elif opcion == 5:
            codigo = input("Ingrese código del recorrido a eliminar: ").strip().upper()
            if eliminar_recorrido(codigo, recorridos, venta):
                print("Recorrido eliminado")
            else:
                print("El código no existe")

        elif opcion == 6:
            print("Programa finalizado.")


main()
