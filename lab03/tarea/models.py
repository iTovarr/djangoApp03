from django.db import models
# Create your models here.

class Categoria(models.Model):
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField()
    def __str__(self): return self.nombre

class Proveedor(models.Model):
    codigo = models.CharField(max_length=20, unique=True) # DNI único
    nombre = models.CharField(max_length=100)
    direccion = models.CharField(max_length=200)
    telefono = models.CharField(max_length=20)
    pagina_web = models.URLField()
    def __str__(self): return self.nombre

class Producto(models.Model):
    id_unico = models.CharField(max_length=50, unique=True)
    nombre = models.CharField(max_length=100)
    precio_actual = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.IntegerField()
    categoria = models.ForeignKey(Categoria, on_delete=models.CASCADE)
    # Un proveedor provee un solo producto (Relación 1 a 1 según el texto)
    proveedor = models.OneToOneField(Proveedor, on_delete=models.CASCADE)
    def __str__(self): return self.nombre

class Cliente(models.Model):
    codigo = models.CharField(max_length=20, unique=True) # DNI único
    nombre = models.CharField(max_length=100)
    # Dirección detallada requerida
    calle = models.CharField(max_length=100)
    numero = models.IntegerField()
    comuna = models.CharField(max_length=100)
    ciudad = models.CharField(max_length=100)
    def __str__(self): return self.nombre

class TelefonoCliente(models.Model):
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE)
    numero = models.CharField(max_length=20)

class Venta(models.Model):
    nro_factura = models.CharField(max_length=20, unique=True)
    fecha = models.DateField()
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE)
    descuento = models.DecimalField(max_digits=10, decimal_places=2)
    monto_final = models.DecimalField(max_digits=10, decimal_places=2)
    # Relación muchos a muchos con Producto a través de un detalle
    productos = models.ManyToManyField(Producto, through='DetalleVenta')

class DetalleVenta(models.Model):
    venta = models.ForeignKey(Venta, on_delete=models.CASCADE)
    producto = models.ForeignKey(Producto, on_delete=models.CASCADE)
    precio_venta = models.DecimalField(max_digits=10, decimal_places=2)
    cantidad = models.IntegerField()
    monto_total_item = models.DecimalField(max_digits=10, decimal_places=2)
