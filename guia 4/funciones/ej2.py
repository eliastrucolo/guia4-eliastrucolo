def calcular_distancia(distancia_km):
    if distancia_km<=5:
        return 2000
    else:
        rest=distancia_km-5
        total=rest*500
        total+=2000
        return total