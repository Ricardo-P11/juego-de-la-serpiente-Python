# CONECTOR PRINCIPAL (AVANCE PASO 2)
from datos import estado
from presentacion import seleccionar_mapa, dibujar_mapa

estado["mapa"] = seleccionar_mapa()

# Bucle principal del juego por turnos
while estado["jugando"]:
    dibujar_mapa(estado)
    tecla = input("Mover (W/A/S/D) o Q para salir: ").lower()

    # Posición actual de la cabeza
    x, y = estado["serpiente"][0]

    # Condicionales para mover según la tecla
    if tecla == "w":
        y -= 1
    elif tecla == "s":
        y += 1
    elif tecla == "a":
        x -= 1
    elif tecla == "d":
        x += 1
    elif tecla == "q":
        estado["jugando"] = False
        continue

    # Revisar si chocó con los bordes o con un obstáculo
    if x < 0 or x >= estado["ancho"] or y < 0 or y >= estado["alto"] or (x, y) in estado["obstaculos"]:
        print("¡Chocaste! Fin del juego.")
        estado["jugando"] = False
    else:
        # Actualizacion del cuerpo de la serpiente 
        nueva_serpiente = [(x, y)]
        largo = len(estado["serpiente"])
        if (x, y) != estado["manzana_roja"]:
            largo -= 1
        for i in range(largo):
            nueva_serpiente.append(estado["serpiente"][i])
        estado["serpiente"] = nueva_serpiente

        # Revisar si comió manzana roja (+10 pts) o verde (+5 pts y velocidad)
        if (x, y) == estado["manzana_roja"]:
            estado["puntos"] += 10
            estado["manzana_roja"] = None
        elif (x, y) == estado["manzana_verde"]:
            estado["puntos"] += 5
            estado["velocidad"] += 0.05
            estado["manzana_verde"] = None

print(f"Juego terminado. Puntos finales: {estado['puntos']}")
