def aplicar_descuento(monto_total,codigo_cupon):
    codigo1="PROA2026"
    codigo2="BELGRANO"
    if codigo_cupon==codigo1:
        descuento = monto_total*0.15
    if codigo_cupon==codigo2:
        descuento = monto_total*0.5


    return monto_total - descuento