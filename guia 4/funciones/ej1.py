def verificar_stock(cantidad_solicitada, stock_disponible):

    if cantidad_solicitada<=stock_disponible:
        print("estock suficiente")
        return True
    else:
        print("estock insuficiente")
        return False

