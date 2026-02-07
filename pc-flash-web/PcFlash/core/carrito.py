class Carrito:
    def __init__(self, request):
        self.request = request
        self.session = request.session
        
        # --- MEJORA: Carrito único por usuario ---
        if request.user.is_authenticated:
            self.cart_key = f"carrito_{request.user.id}"
        else:
            self.cart_key = "carrito_invitado"

        carrito = self.session.get(self.cart_key)
        if not carrito:
            carrito = self.session[self.cart_key] = {}
        self.carrito = carrito

    def agregar(self, producto):
        producto_id = str(producto.id)
        if producto_id not in self.carrito.keys():
            # Capturamos la URL de la imagen si existe
            if producto.imagen and hasattr(producto.imagen, 'url'):
                imagen_url = producto.imagen.url
            else:
                imagen_url = ""

            self.carrito[producto_id] = {
                "producto_id": producto.id,
                "nombre": producto.nombre,
                "precio": str(producto.precio),
                "cantidad": 1,
                "imagen": imagen_url
            }
        else:
            self.carrito[producto_id]["cantidad"] += 1
    
        self.guardar_carrito()

    def eliminar(self, producto):
        producto_id = str(producto.id)
        if producto_id in self.carrito:
            del self.carrito[producto_id]
            self.guardar_carrito()

    def restar(self, producto):
        producto_id = str(producto.id)
        if producto_id in self.carrito.keys():
            self.carrito[producto_id]["cantidad"] -= 1
            if self.carrito[producto_id]["cantidad"] < 1:
                self.eliminar(producto)
            else:
                self.guardar_carrito()

    def limpiar(self):
        self.session[self.cart_key] = {}
        self.session.modified = True

    def guardar_carrito(self):
        self.session[self.cart_key] = self.carrito
        self.session.modified = True