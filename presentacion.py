# CAPA 1: PRESENTACIÓN
# Módulo: Gestor de entradas (Caso de uso) 
def seleccionar_mapa():
    print("___SNAKE GAME___")
    print("1. Mapa de Tierra (Obstáculos: piedras)")
    print("2. Mapa de Selva (Obstáculos: árboles)")
    opcion = input("Seleccione un mapa (1 o 2): ")
    if opcion =="2":
        return "Selva"
    else:
        return "Tierra"

# Módulo: Renderizado
def dibujar_mapa(estado):
    print(f"\nMapa: {estado['mapa'].upper()} | Puntos: {estado['puntos']}")

    for y in range(estado["alto"]):
        fila = ""
        for x in range(estado["ancho"]):
            if (x, y) == estado["serpiente"][0]:
                fila += "0"
            elif (x, y) in estado["serpiente"]:
                fila += "0"
            else:
                fila += "."
        print(fila)
        

            


