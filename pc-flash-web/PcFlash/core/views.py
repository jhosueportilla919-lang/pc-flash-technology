from django.shortcuts import render, redirect, get_object_or_404
from django.views.generic import TemplateView, DetailView
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import logout
from django.contrib import messages
from .models import Producto 
from .carrito import Carrito
from django.contrib.auth.decorators import login_required
from django.utils.decorators import method_decorator
from django.views.decorators.cache import never_cache

# --- VISTAS BASADAS EN CLASES ---

@method_decorator(never_cache, name='dispatch')
class IndexView(TemplateView):
    template_name = 'core/index.html'

@method_decorator(never_cache, name='dispatch')
class LoginView(TemplateView):
    template_name = 'core/Login.html'

class ContactoView(TemplateView):
    template_name = 'core/contacto.html'

@method_decorator(never_cache, name='dispatch')
class TiendaView(TemplateView):
    template_name = 'core/tienda.html'
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['productos'] = Producto.objects.all()
        return context

class DetallesProductoView(DetailView):
    model = Producto
    template_name = 'core/detalles_producto.html'
    context_object_name = 'producto'

# --- VISTAS DE USUARIO ---

def registro(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            usuario = form.cleaned_data.get('username')
            messages.success(request, f'¡Bienvenido {usuario}! Cuenta creada con éxito.')
            return redirect('login')
    else:
        form = UserCreationForm()
    return render(request, 'core/registro.html', {'form': form})

@never_cache
def cerrar_sesion(request):
    logout(request) 
    request.session.flush()
    messages.info(request, "Has cerrado sesión correctamente.")
    return redirect('index')

def nosotros(request):
    return render(request, 'core/nosotros.html')

# --- LÓGICA DEL CARRITO ---

@login_required(login_url='registro')
@never_cache
def ver_carrito(request):
    cart = Carrito(request)
    print("CONTENIDO DEL CARRITO:", cart.carrito)
    return render(request, 'core/carrito.html', {'carrito_contenido': cart.carrito})

@login_required(login_url='registro')
def agregar_producto(request, producto_id):
    cart = Carrito(request)
    producto = get_object_or_404(Producto, id=producto_id)
    cart.agregar(producto=producto)
    
    # Si viene del carrito, se queda en el carrito; si viene de tienda, vuelve a tienda.
    if 'carrito' in request.META.get('HTTP_REFERER', ''):
        return redirect("carrito")
    
    messages.success(request, f"¡{producto.nombre} añadido!")
    return redirect("tienda")

@login_required(login_url='registro')
def eliminar_producto(request, producto_id):
    cart = Carrito(request)
    producto = get_object_or_404(Producto, id=producto_id)
    cart.eliminar(producto=producto)
    messages.warning(request, f"{producto.nombre} eliminado.")
    return redirect("carrito")

@login_required(login_url='registro')
def restar_producto(request, producto_id):
    cart = Carrito(request)
    producto = get_object_or_404(Producto, id=producto_id)
    cart.restar(producto=producto) # Asegúrate de que en tu carrito.py el método se llame 'restar'
    return redirect("carrito")

@login_required(login_url='registro')
def limpiar_carrito(request):
    cart = Carrito(request)
    cart.limpiar() # Asegúrate de que en tu carrito.py el método se llame 'limpiar'
    messages.info(request, "El carrito se ha vaciado.")
    return redirect("carrito")