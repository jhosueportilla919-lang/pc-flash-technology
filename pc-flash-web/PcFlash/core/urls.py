from django.urls import path
from . import views

urlpatterns = [
    # Páginas principales
    path('', views.IndexView.as_view(), name='index'),
    path('contacto/', views.ContactoView.as_view(), name='contacto'), 
    path('tienda/', views.TiendaView.as_view(), name='tienda'),
    path('nosotros/', views.nosotros, name='nosotros'), 
    path('registro/', views.registro, name='registro'), 
    
    # Producto y Detalles
    path('producto/detalle/<int:pk>/', views.DetallesProductoView.as_view(), name='detalles_producto'),
    
    # --- LÓGICA DEL CARRITO ---
    path('carrito/', views.ver_carrito, name='carrito'),
    path('carrito/agregar/<int:producto_id>/', views.agregar_producto, name='add'),
    path('carrito/eliminar/<int:producto_id>/', views.eliminar_producto, name='del'),
    path('carrito/restar/<int:producto_id>/', views.restar_producto, name='sub'), 
    path('carrito/limpiar/', views.limpiar_carrito, name='cls'),

    # --- AUTENTICACIÓN ---
    path('logout/', views.cerrar_sesion, name='logout'),
]