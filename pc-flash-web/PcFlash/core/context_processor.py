def importe_total_carrito(request):
    total = 0
    unidades = 0
    
    # 1. Identificamos qué carrito buscar (Igual que en carrito.py)
    if request.user.is_authenticated:
        cart_key = f"carrito_{request.user.id}"
    else:
        cart_key = "carrito_invitado"

    # 2. Obtenemos el carrito de la sesión
    carrito = request.session.get(cart_key, {})

    # 3. Calculamos totales recorriendo el diccionario
    for key, value in carrito.items():
        try:
            # Dinero total
            total += float(value["precio"]) * value["cantidad"]
            # Cantidad de productos total
            unidades += value["cantidad"]
        except (KeyError, ValueError):
            continue
                
    # Retornamos AMBOS valores
    return {
        "importe_total_carrito": total,
        "unidades_total": unidades, # Esto es para el circulito del 🛒
    }