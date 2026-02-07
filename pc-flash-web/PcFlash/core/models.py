from django.db import models
from django.contrib.auth.models import User


# =========================
# MODELOS BASE
# =========================
class Persona(models.Model):
    # Relación con el usuario de Django
    user = models.OneToOneField(
    User,
    on_delete=models.CASCADE,
    null=True,
    blank=True
)
    nombres = models.CharField(max_length=50)
    apellidos = models.CharField(max_length=50)

    # Temporalmente permite null para evitar errores de migración
    cedula_ruc = models.CharField(
        max_length=13,
        unique=True,
        null=True,
        blank=True
    )

    edad = models.IntegerField()
    direccion = models.TextField()
    correo = models.EmailField()
    fecha_nacimiento = models.DateField()
    telefono = models.CharField(max_length=10)
    convencional = models.CharField(max_length=9, blank=True, null=True)

    def __str__(self):
        return f"{self.nombres} {self.apellidos}"


# Herencia
class Cliente(Persona):
    pass


class Duenio(Persona):
    pass


# =========================
# MODELOS DE CATÁLOGO
# =========================
class Categoria(models.Model):
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField()
    imagen = models.ImageField(upload_to='categorias/', blank=True, null=True)
    fecha_creacion = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.nombre


class Proveedor(models.Model):
    razon_social = models.CharField(max_length=100)
    ruc = models.CharField(max_length=13)
    telefonoContacto = models.CharField(max_length=10)
    correo = models.EmailField()
    direccion = models.TextField()

    def __str__(self):
        return self.razon_social


# =========================
# INFRAESTRUCTURA
# =========================
class Puesto(models.Model):
    duenio = models.ForeignKey(
        Duenio,
        on_delete=models.CASCADE,
        related_name='puestos'
    )
    nombre = models.CharField(max_length=100)
    ubicacion = models.CharField(max_length=100)
    fecha_asignacion = models.DateField()
    fecha_vencimiento = models.DateField()

    def __str__(self):
        return self.nombre


class Horario(models.Model):
    puesto = models.ForeignKey(
        Puesto,
        on_delete=models.CASCADE,
        related_name='horarios'
    )
    horaApertura = models.TimeField()
    horaCierre = models.TimeField()
    dia = models.CharField(max_length=20)
    fechaCreacion = models.DateTimeField(auto_now_add=True)
    fechaModificacion = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.dia}: {self.horaApertura} - {self.horaCierre}"


# =========================
# NEGOCIO
# =========================
class Producto(models.Model):
    categoria = models.ForeignKey(
        Categoria,
        on_delete=models.SET_NULL,
        null=True,
        related_name='productos'
    )
    proveedor = models.ForeignKey(
        Proveedor,
        on_delete=models.SET_NULL,
        null=True,
        related_name='productos'
    )
    puesto = models.ForeignKey(
        Puesto,
        on_delete=models.CASCADE,
        related_name='productos'
    )

    nombre = models.CharField(max_length=100)
    descripcion = models.TextField()
    precio = models.DecimalField(max_digits=10, decimal_places=2)
    # --- CAMPO AÑADIDO PARA EL CARRITO ---
    imagen = models.ImageField(upload_to='productos/', null=True, blank=True)
    # -------------------------------------
    peso = models.DecimalField(max_digits=10, decimal_places=2)
    cantidad = models.IntegerField()
    codigo_barras = models.CharField(max_length=13)

    def __str__(self):
        return self.nombre


class Venta(models.Model):
    cliente = models.ForeignKey(
        Cliente,
        on_delete=models.CASCADE,
        related_name='ventas'
    )
    fechaVenta = models.DateTimeField(auto_now_add=True)
    estado = models.CharField(max_length=20, default='Completado')

    def __str__(self):
        return f"Venta {self.id} - {self.cliente}"


class DetalleVenta(models.Model):
    venta = models.ForeignKey(
        Venta,
        on_delete=models.CASCADE,
        related_name='detalles'
    )
    producto = models.ForeignKey(
        Producto,
        on_delete=models.SET_NULL,
        null=True
    )
    cantidad = models.IntegerField()
    precio = models.DecimalField(max_digits=10, decimal_places=2)
    valor_final = models.DecimalField(max_digits=10, decimal_places=2, blank=True)

    def save(self, *args, **kwargs):
        if not self.valor_final:
            self.valor_final = self.cantidad * self.precio
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.cantidad} x {self.producto}"


