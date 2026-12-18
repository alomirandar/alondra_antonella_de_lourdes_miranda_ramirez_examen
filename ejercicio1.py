def mostrarMenu():
    print("========== MENÚ PRINCIPAL ==========")
    print("1. Unidades por categoría")
    print("2. Búsqueda de herramientas por rango de precio")
    print("3. Actualizar precio de herramienta")
    print("4. Agregar herramienta")
    print("5. Eliminar herramienta")
    print("6. Salir")
    print("=====================================")


def leer_opcion():
    opcionValida = False
    opcion = 0
    while not opcionValida:
        try:
            opcion = int(input("Ingrese opción: "))
            if 1 <= opcion <= 6:
                opcionValida = True
            else:
                print("Debe seleccionar una opción válida")
        except ValueError:
            print("Debe seleccionar una opción válida")
    return opcion


def unidades_categoria(herramientas, bodega, categoria):
    categoriaBuscada = categoria.strip().lower()
    totalUnidades = 0
    for codigo, datos in herramientas.items():
        if datos[1].lower() == categoriaBuscada:
            if codigo in bodega:
                totalUnidades += bodega[codigo][1]
    print(f"El total de unidades disponibles es: {totalUnidades}")


def busqueda_precio(herramientas, bodega, p_min, p_max):
    encontradas = []
    for codigo, datosBodega in bodega.items():
        precio = datosBodega[0]
        unidades = datosBodega[1]
        if p_min <= precio <= p_max and unidades > 0:
            if codigo in herramientas:
                nombre = herramientas[codigo][0]
                encontradas.append(f"{nombre}--{codigo}")

    if len(encontradas) == 0:
        print("No hay herramientas en ese rango de precios.")
    else:
        encontradas.sort()
        print(f"Las herramientas encontradas son: {encontradas}")


def buscar_codigo(diccionario, codigo):
    codigoBuscado = codigo.strip().upper()
    for clave in diccionario:
        if clave.upper() == codigoBuscado:
            return True
    return False


def actualizar_precio(bodega, codigo, nuevo_precio):
    codigoNormalizado = codigo.strip().upper()
    if buscar_codigo(bodega, codigoNormalizado):
        for clave in bodega:
            if clave.upper() == codigoNormalizado:
                bodega[clave][0] = nuevo_precio
                return True
    return False


def validarCodigo(codigo):
    return len(codigo.strip()) > 0


def validarNombre(nombre):
    return len(nombre.strip()) > 0


def validarCategoria(categoria):
    return len(categoria.strip()) > 0


def validarSubcategoria(subcategoria):
    return len(subcategoria.strip()) > 0


def validarMarca(marca):
    return len(marca.strip()) > 0


def validarPaisOrigen(pais_origen):
    return len(pais_origen.strip()) > 0


def validarEsElectrica(es_electrica):
    valor = es_electrica.strip().lower()
    return valor == "s" or valor == "n"


def validarPrecio(precio):
    return isinstance(precio, int) and precio > 0


def validarUnidades(unidades):
    return isinstance(unidades, int) and unidades >= 0


def agregar_herramienta(herramientas, bodega, codigo, nombre, categoria, subcategoria, marca, pais_origen, es_electrica, precio, unidades):
    codigoNormalizado = codigo.strip().upper()
    if buscar_codigo(herramientas, codigoNormalizado):
        return False

    herramientas[codigoNormalizado] = [
        nombre.strip(),
        categoria.strip(),
        subcategoria.strip(),
        marca.strip(),
        pais_origen.strip(),
        es_electrica
    ]
    bodega[codigoNormalizado] = [precio, unidades]
    return True


def eliminar_herramienta(herramientas, bodega, codigo):
    codigoNormalizado = codigo.strip().upper()
    if buscar_codigo(herramientas, codigoNormalizado) and buscar_codigo(bodega, codigoNormalizado):
        claveHerramienta = ""
        for clave in herramientas:
            if clave.upper() == codigoNormalizado:
                claveHerramienta = clave
                break

        claveBodega = ""
        for clave in bodega:
            if clave.upper() == codigoNormalizado:
                claveBodega = clave
                break

        del herramientas[claveHerramienta]
        del bodega[claveBodega]
        return True
    return False


def main():
    herramientas = {
        'H001': ['Taladro Percutor', 'electrica', 'taladro', 'Bosch', 'Alemania', True],
        'H002': ['Martillo Carpintero', 'manual', 'martillo', 'Stanley', 'USA', False],
        'H003': ['Sierra Circular', 'electrica', 'sierra', 'DeWalt', 'USA', True],
        'H004': ['Nivel Laser', 'medicion', 'nivel', 'Leica', 'Suiza', True],
        'H005': ['Juego Llaves', 'manual', 'llave', 'Tramontina', 'Brasil', False],
        'H006': ['Lijadora Orbital', 'electrica', 'lijadora', 'Makita', 'Japon', True]
    }

    bodega = {
        'H001': [89990, 8],
        'H002': [12990, 15],
        'H003': [149990, 3],
        'H004': [199990, 0],
        'H005': [34990, 6],
        'H006': [79990, 4]
    }

    salir = False
    while not salir:
        mostrarMenu()
        opcion = leer_opcion()

        if opcion == 1:
            categoria = input("Ingrese categoría a consultar: ")
            unidades_categoria(herramientas, bodega, categoria)

        elif opcion == 2:
            rangoValido = False
            pMin = 0
            pMax = 0
            while not rangoValido:
                try:
                    pMin = int(input("Ingrese precio mínimo: "))
                    pMax = int(input("Ingrese precio máximo: "))
                    if pMin < 0 or pMax < 0 or pMin > pMax:
                        print("El precio mínimo debe ser mayor o igual a cero y menor o igual al precio máximo")
                    else:
                        rangoValido = True
                except ValueError:
                    print("Debe ingresar valores enteros")

            busqueda_precio(herramientas, bodega, pMin, pMax)

        elif opcion == 3:
            continuarActualizando = True
            while continuarActualizando:
                codigo = input("Ingrese código de la herramienta: ").upper()
                precioValido = False
                nuevoPrecio = 0
                while not precioValido:
                    try:
                        nuevoPrecio = int(input("Ingrese nuevo precio: "))
                        if nuevoPrecio > 0:
                            precioValido = True
                        else:
                            print("Error: El precio debe ser un número entero mayor que cero.")
                    except ValueError:
                        print("Error: Debe ingresar un valor entero.")

                if actualizar_precio(bodega, codigo, nuevoPrecio):
                    print("Precio actualizado")
                else:
                    print("El código no existe")

                respuesta = input("¿Desea actualizar otro precio (s/n)?: ").strip().lower()
                while respuesta != "s" and respuesta != "n":
                    respuesta = input("¿Desea actualizar otro precio (s/n)?: ").strip().lower()

                if respuesta == "n":
                    continuarActualizando = False

        elif opcion == 4:
            codigo = input("Ingrese código de la herramienta: ")
            if not validarCodigo(codigo):
                print("Error: El código no puede estar vacío.")
            else:
                nombre = input("Ingrese nombre: ")
                if not validarNombre(nombre):
                    print("Error: El nombre no puede estar vacío.")
                else:
                    categoria = input("Ingrese categoría: ")
                    if not validarCategoria(categoria):
                        print("Error: La categoría no puede estar vacía.")
                    else:
                        subcategoria = input("Ingrese subcategoría: ")
                        if not validarSubcategoria(subcategoria):
                            print("Error: La subcategoría no puede estar vacía.")
                        else:
                            marca = input("Ingrese marca: ")
                            if not validarMarca(marca):
                                print("Error: La marca no puede estar vacía.")
                            else:
                                paisOrigen = input("Ingrese país de origen: ")
                                if not validarPaisOrigen(paisOrigen):
                                    print("Error: El país de origen no puede estar vacío.")
                                else:
                                    esElectricaTexto = input("¿Es eléctrica? (s/n): ")
                                    if not validarEsElectrica(esElectricaTexto):
                                        print("Error: Debe ingresar 's' o 'n'.")
                                    else:
                                        esElectricaBool = esElectricaTexto.strip().lower() == "s"
                                        try:
                                            precio = int(input("Ingrese precio: "))
                                            if not validarPrecio(precio):
                                                print("Error: El precio debe ser un número entero mayor que cero.")
                                            else:
                                                try:
                                                    unidades = int(input("Ingrese unidades: "))
                                                    if not validarUnidades(unidades):
                                                        print("Error: Las unidades deben ser un número entero mayor o igual a cero.")
                                                    else:
                                                        if agregar_herramienta(
                                                            herramientas, bodega, codigo, nombre,
                                                            categoria, subcategoria, marca, paisOrigen,
                                                            esElectricaBool, precio, unidades
                                                        ):
                                                            print("Herramienta agregada")
                                                        else:
                                                            print("El código ya existe")
                                                except ValueError:
                                                    print("Error: Las unidades deben ser un número entero.")
                                        except ValueError:
                                            print("Error: El precio debe ser un número entero.")

        elif opcion == 5:
            codigo = input("Ingrese código de la herramienta a eliminar: ").upper()
            if eliminar_herramienta(herramientas, bodega, codigo):
                print("Herramienta eliminada")
            else:
                print("El código no existe")

        elif opcion == 6:
            salir = True
            print("Programa finalizado.")


if __name__ == "__main__":
    main()