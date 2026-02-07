from django.contrib import admin
from .models import (
    Persona, Cliente, Duenio, Categoria, Proveedor,
    Puesto, Horario, Producto, Venta, DetalleVenta
)

# --- Inlines ---
class DetalleVentaInline(admin.TabularInline):
    model = DetalleVenta
    extra = 1

class HorarioInline(admin.TabularInline):
    model = Horario
    extra = 1

# --- Admin Configs ---

class PersonaAdmin(admin.ModelAdmin):
    list_display = ('nombres', 'apellidos', 'cedula_ruc', 'correo', 'telefono')
    search_fields = ('nombres', 'apellidos', 'cedula_ruc')
    list_filter = ('edad',)

class ProductoAdmin(admin.ModelAdmin):
    # Mostramos la imagen en la lista general para verificar que exista
    list_display = ('nombre', 'categoria', 'precio', 'cantidad', 'puesto', 'imagen')
    list_filter = ('categoria', 'proveedor', 'puesto')
    search_fields = ('nombre', 'codigo_barras')

    fieldsets = (
        ('Información Básica', {
            # Aquí se activa el apartado para subir la foto en el admin
            'fields': ('nombre', 'descripcion', 'codigo_barras', 'imagen') 
        }),
        ('Relaciones', {
            'fields': ('categoria', 'proveedor', 'puesto')
        }),
        ('Detalles de Inventario', {
            'fields': ('precio', 'cantidad', 'peso')
        }),
    )

class VentaAdmin(admin.ModelAdmin):
    list_display = ('id', 'cliente', 'fechaVenta', 'estado')
    list_filter = ('fechaVenta', 'estado')
    search_fields = ('cliente__nombres', 'cliente__apellidos', 'cliente__cedula_ruc')
    inlines = [DetalleVentaInline]

class PuestoAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'duenio', 'ubicacion', 'fecha_vencimiento')
    search_fields = ('nombre', 'ubicacion', 'duenio__nombres')
    inlines = [HorarioInline]

# --- Registros ---
# Nota: Cada modelo se registra una sola vez con su clase Admin correspondiente
admin.site.register(Persona, PersonaAdmin)
admin.site.register(Cliente, PersonaAdmin) 
admin.site.register(Duenio, PersonaAdmin)
admin.site.register(Producto, ProductoAdmin)
admin.site.register(Venta, VentaAdmin)
admin.site.register(Puesto, PuestoAdmin)
admin.site.register(Categoria)
admin.site.register(Proveedor)