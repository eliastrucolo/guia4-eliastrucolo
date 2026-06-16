def calcular_recargo(monto_actual, metodo_de_pago):
    if metodo_de_pago=="tarjeta":
        extra=monto_actual*0.10
        monto_actual+=extra
    elif metodo_de_pago=="efectivo":
        descuento=monto_actual*0.15
        monto_actual-=descuento
    return monto_actual