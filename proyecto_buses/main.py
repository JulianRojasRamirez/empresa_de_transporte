from buses import Transporte, Trayecto, Pasajero


lista_transportes: list[Transporte] = []

def registrar_bus():
    agregar_vehiculo = True
    while(agregar_vehiculo):
        while(True):
            try:
                placa = input(f"Ingrese el número de la placa del vehiculo: ")
                if (placa.strip() == ""):
                    raise ValueError(f"ERROR: El nombre del vehiculo no puede ser vacío") 
                else:
                    break
            except ValueError as error:
                print(error)

        while(True):
            try:
                try:
                    print("¿Que tipo de vehiculo es?")
                    print("1. Buseta intermunicipal")
                    print("2. Buseta interveredal")
                    print("3. Moto-taxi")
                    eleccion_vehiculo = int(input("Ingrese una opción: "))
                except ValueError:
                    raise ValueError(f"ERROR: La opcion que digitaste no es valida")
                if (eleccion_vehiculo <= 0 or eleccion_vehiculo > 3):
                    raise ValueError(f" ERROR: La opcion que digitaste no es valida")
                elif(eleccion_vehiculo == 1):
                    tipo_vehiculo = "Buseta intermunicipal"
                    break
                elif(eleccion_vehiculo == 2):
                    tipo_vehiculo = "Buseta interveredal"
                    break
                elif(eleccion_vehiculo == 3):
                    tipo_vehiculo = "Moto-taxi"
                    break
            except ValueError as error:
                print(error)

        vehiculo = Transporte(placa, tipo_vehiculo)

        agregar_ruta = True
        while(agregar_ruta):
            while(True):
                try:
                    print("Ingrese la ruta")
                    origen = input("Origen: ")
                    if (origen.strip() == ""):
                        raise ValueError("ERROR: El origen no puede estar vacio")
                    else:
                        break
                except ValueError as error:
                    print(error)
            while(True):
                try:
                    destino = input("Destino: ")
                    if (destino.strip() == ""):
                        raise ValueError("ERROR: El destino no puede estar vacio")
                    else:
                        break
                except ValueError as error:
                    print(error)
            while(True):
                try:
                    try:
                        precio = int(input("Precio: "))
                    except ValueError:
                        raise ValueError("ERROR: El precio de la ruta no es un número o esta vacio")
                    if (precio <= 0):
                        raise ValueError("ERROR: El precio de la ruta no puede ser menor o igual a 0")
                    else:
                        trayecto = Trayecto(origen, destino, precio)
                        break
                except ValueError as error:
                    print(error)

            agregar_pasajeros = True
            while(agregar_pasajeros):
                while (True):
                    try:
                        print("Ingrese pasajero")
                        genero = input("Genero del pasajero (M/F): ")
                        if (genero.strip() == ""):
                            raise ValueError("ERROR: El genero no puede estar vacio")
                        if (genero.lower() != "m" and genero.lower() != "f"):
                            raise ValueError("ERROR: La opción que escogiste no es valida")
                        else:
                            break
                    except ValueError as error:
                        print(error)
                while(True):
                    try:
                        try:    
                            edad = int(input("Ingrese la edad del pasajero: "))
                        except ValueError:
                            raise ValueError("ERROR: La edad que pusiste no es valida")
                        if (edad <= 0):
                            raise ValueError("ERROR: La edad no puede ser menor o igual a 0")
                        else:
                            pasajero = Pasajero(genero, edad)
                            trayecto.pasajeros.append(pasajero)
                            print("Pasajero registrado correctamente")
                            break
                    except ValueError as error:
                        print(error)
                while(True):
                    try:
                        ingresar_otro_pasajero = input("¿Desea ingresar otro pasajero? (s/n): ")
                        if (ingresar_otro_pasajero.lower() != "s" and ingresar_otro_pasajero.lower() != "n"):
                            raise ValueError("ERROR: La opción que escogiste no es valida")
                        if(ingresar_otro_pasajero.lower() == "n"):
                            agregar_pasajeros = False
                            break
                        else:
                            break
                    except ValueError as error:
                        print(error)

            vehiculo.rutas.append(trayecto)
            print("Ruta registrada correctamente")

            while(True):
                try:
                    continuar = input("¿Deseas ingresar otra ruta? (s/n): ")
                    if (continuar.lower() != "n" and continuar.lower() != "s"):
                        raise ValueError("ERROR: La opción que escogiste no es valida")
                    if (continuar.lower() == "n"):
                        agregar_ruta = False
                        break
                    else:
                        break
                except ValueError as error:
                    print(error)

        lista_transportes.append(vehiculo)
        print("Vehiculo registrado correctamente")

        while(True):
            try:
                ingresar_otro_vehiculo = input("¿Deseas ingresar otro transporte? (s/n): ")
                if (ingresar_otro_vehiculo.lower() != "n" and ingresar_otro_vehiculo.lower() != "s"):
                    raise ValueError("ERROR: La opción que escogiste no es valida")
                if (ingresar_otro_vehiculo.lower() == "n"):
                    agregar_vehiculo = False
                    break
                else:
                    break
            except ValueError as error:
                        print(error)

def total_recaudado():
    total_dinero = 0
    for transporte in lista_transportes:
        for trayecto in transporte.rutas:
            for pasajero in trayecto.pasajeros:
                if pasajero.edad < 18:
                    total_dinero += trayecto.precio * 0.8
                else:
                    total_dinero += trayecto.precio
    return total_dinero

def buseta_intermunicipal_recaudo():
    buseta_mas_recaudo = ""
    mayor_recaudo = 0

    for transporte in lista_transportes:
        if (transporte.tipo_vehiculo == "Buseta intermunicipal"):
            total_dinero = 0
            for trayecto in transporte.rutas:
                for pasajero in trayecto.pasajeros:
                    if pasajero.edad < 18:
                        total_dinero += trayecto.precio * 0.8
                    else:
                        total_dinero += trayecto.precio
            if total_dinero > mayor_recaudo:
                mayor_recaudo = total_dinero
                buseta_mas_recaudo = transporte.placa
    return buseta_mas_recaudo, mayor_recaudo

def ruta_menos_recaudo():
    ruta_con_menos_recaudo = None
    menor_total = None

    for transporte in lista_transportes:
            for trayecto in transporte.rutas:
                total = 0
                for pasajero in trayecto.pasajeros:
                    if pasajero.edad < 18:
                        total += trayecto.precio * 0.8
                    else:
                        total += trayecto.precio
                if (menor_total is None or menor_total > total):
                    menor_total = total
                    ruta_con_menos_recaudo = trayecto
    return f"{ruta_con_menos_recaudo.origen} -> {ruta_con_menos_recaudo.destino}", menor_total

def comparacion_recaudo():
    recuado_interveredal= 0
    recuado_intermunicipal = 0

    for transporte in lista_transportes:
        if (transporte.tipo_vehiculo == "Buseta intermunicipal"):
            for trayecto in transporte.rutas:
                for pasajero in trayecto.pasajeros:
                    if pasajero.edad < 18:
                        recuado_intermunicipal += trayecto.precio * 0.8
                    else:
                        recuado_intermunicipal += trayecto.precio
        elif (transporte.tipo_vehiculo == "Buseta interveredal"):
            for trayecto in transporte.rutas:
                for pasajero in trayecto.pasajeros:
                    if pasajero.edad < 18:
                        recuado_interveredal += trayecto.precio * 0.8
                    else:
                        recuado_interveredal += trayecto.precio

    print("\n--- Comparación de Recaudos ---")
    print(f"Total intermunicipales: {recuado_intermunicipal}")
    print(f"Total interveredales: {recuado_interveredal}")

    if recuado_intermunicipal > recuado_interveredal:
        print("Los transportes intermunicipales dejan más dinero.")
    elif recuado_interveredal > recuado_intermunicipal:
        print("Los transportes interveredales dejan más dinero.")
    else:
        print("Ambos tipos de transporte dejan la misma cantidad de dinero.")

def total_descuento():
    total_descuentos = 0
    total_descuentos_f = 0

    for transporte in lista_transportes:
        for trayecto in transporte.rutas:
            for pasajero in trayecto.pasajeros:
                if (pasajero.edad < 18):
                    total_descuentos += trayecto.precio * 0.2
                    if (pasajero.genero.lower() == "f"):
                        total_descuentos_f += trayecto.precio * 0.2
    return total_descuentos, total_descuentos_f

def menu():
    opcion = 0
    while opcion != 7:
        try:
            try:
                print("--------------------------------")
                print("1. Ingresar vehiculo")
                print("2. Total recaudado")
                print("3. Buseta intermunicipal que más dinero recaudó")
                print("4. Ruta que menos dinero recaudó")
                print("5. Comparar recaudo entre intermunicipales e interveredales")
                print("6. Dinero total de los descuentos otorgados")
                print("7. salir")
                print("---------------------------------")
                opcion = int(input("Ingrese una opción: "))

            except ValueError:
                raise ValueError(f"ERROR: La opcion que digitaste no es valida")
            if (opcion <= 0 or opcion > 7):
                raise ValueError(f"ERROR: La opcion que digitaste no es valida")
            elif opcion == 1:
                registrar_bus()
            elif opcion == 2:
                if (len(lista_transportes) != 0):
                    dinero_total = total_recaudado()
                    print(f"Total recaudado: ${dinero_total}")
                else:
                    raise ValueError("ERROR: No hay transportes registrados")
            elif opcion == 3:
                if (len(lista_transportes) != 0):
                    buseta, dinero = buseta_intermunicipal_recaudo()
                    print(f"La buseta intermunicipal que más recaudo fue: {buseta} con ${dinero}")
                else:
                    raise ValueError("ERROR: No hay transportes registrados")
            elif opcion == 4:
                if (len(lista_transportes) != 0):
                    ruta, dinero = ruta_menos_recaudo()
                    print(f"La ruta que menos recuado fue: {ruta} con ${dinero}")       
                else:
                    raise ValueError("ERROR: No hay transportes registrados")
            elif opcion == 5:
                if (len(lista_transportes) != 0):
                    comparacion_recaudo()
                else:
                    raise ValueError("ERROR: No hay transportes registrados")
            elif opcion == 6:
                total_normal, total_mujeres = total_descuento()
                print(f"El dinero total de los descuentos otorgados es de: {total_normal}")
                print(f"El dinero total de los descuentos otorgados a las personas con el genero femenino es de: {total_mujeres}")
            elif opcion == 7:
                print("Saliendo...")

        except ValueError as error:
            print(error)




def main():
    menu()

if __name__ == "__main__":
    main()