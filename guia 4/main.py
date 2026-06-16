from funciones.ej1 import *

stock=10

cantidad=int(input("que cantidad desea llevar?"))

while cantidad != -1:
    res = verificar_stock(cantidad, stock)
    if res:
        stock -= cantidad
    cantidad=int(input("que cantidad desea llevar?"))

