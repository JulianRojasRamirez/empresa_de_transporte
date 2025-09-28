class Transporte:
    
    placa = ""
    tipo_vehiculo = ""
    rutas = []

    def __init__(self, placa, tipo_vehiculo):
        self.placa = placa
        self.tipo_vehiculo = tipo_vehiculo
        self.rutas = []


class Pasajero:

    genero = ""
    edad = 0

    def __init__(self, genero, edad):
        self.genero = genero
        self.edad = edad

class Trayecto:
    origen = ""
    destino = ""
    precio = 0
    pasajeros = []

    def __init__(self, origen, destino, precio):
        self.origen = origen
        self.destino = destino
        self.precio = precio
        self.pasajeros = []