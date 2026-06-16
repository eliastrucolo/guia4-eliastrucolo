from funciones.ej4 import *

monto=int(input("cuanto monto desea recargar? "))
pago=input("cual sera su metodo de pago? ")
recargo=calcular_recargo(monto, pago)
print(recargo)