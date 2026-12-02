# CONECTOR PRINCIPAL (AVANCE PASO 1)
from datos import estado
from presentacion import seleccionar_mapa, dibujar_mapa

estado["mapa"] = seleccionar_mapa()
dibujar_mapa(estado)
