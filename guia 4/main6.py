from funciones.ej1 import*
from funciones.ej2 import*
from funciones.ej3 import*
from funciones.ej4 import*
from funciones.ej5 import*
from funciones.ej6 import*

print("1)cargador")
print("2)funda")
print("3)pendrive")
stok1=10
stok2=5
stok3=7
m=int(input("que producto desea llevar? "))
c=int(input("cuantos desea llevar? "))
if m==1:
    if verificar_stock(c, stok1):
        print("stock suficiente")
        precio = 9000
        precioo=precio*c
elif m==2:
    if c<=stok2:
        stok2-=c
        print(stok2)
        precio = 3500
        precioo=precio*c
elif m==3:
    if c<=stok3:
        stok3-=c
        print(stok3)
        precio = 7500
        precioo=precio*c
ditancia=int(input("que distancia hay hasta el luar de la entrega (km)? "))
total=calcular_distancia(ditancia)
print(total)
precio=10000
codigo=input("ingrese el codigo de su cupon ")
t=aplicar_descuento(precio,codigo)
print (t)
monto=int(input("cuanto monto desea recargar? "))
pago=input("cual sera su metodo de pago? ")
recargo=calcular_recargo(monto, pago)
print(recargo)
monto=int(input("cuanto pagaste? "))
puntos_total=calcular_puntos (monto)
print(puntos_total)
fina=precioo-recargo
resumen=mostrar_resumen(ditancia, puntos_total, fina)
print(resumen)