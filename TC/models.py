from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Componente(models.Model):
    CATEGORIAS = [
        ('Procesador', 'Procesador'),
        ('Tarjeta de video', 'Tarjeta de video'),
        ('Memoria RAM', 'Memoria RAM'),
        ('Almacenamiento', 'Almacenamiento (SSD/HDD)'),
        ('Fuente de poder', 'Fuente de poder'),
        ('Gabinete', 'Gabinete'),
    ]

    id = models.AutoField(primary_key=True)
    nombre = models.CharField(max_length=100, verbose_name='Nombre')
    detalle = models.CharField(max_length=100, verbose_name='Detalle', blank=True)
    marca = models.CharField(max_length=50, verbose_name='Marca')
    categoria = models.CharField(max_length=30, choices=CATEGORIAS, verbose_name='Categoria')
    precio = models.IntegerField(verbose_name='Precio')
    stock = models.IntegerField(verbose_name='Stock')
    fecha_ingreso = models.DateField(verbose_name='Fecha de ingreso')
    imagen = models.ImageField(upload_to='componentes/', verbose_name='Imagen')

    def __str__(self):
        fila = 'Nombre: ' + self.nombre + ' - ' + 'Marca: ' + self.marca
        return fila

    def delete(self, using=None, keep_parents=False):
        self.imagen.storage.delete(self.imagen.name)
        super().delete()

        
class Cliente(models.Model):
    usuario = models.ForeignKey(User, on_delete=models.CASCADE)
    rut = models.CharField(max_length=12)
    telefono = models.CharField(max_length=15)
    direccion = models.CharField(max_length=100)

    def __str__(self):
        return self.usuario.username


class Pedido(models.Model):
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE)
    fecha = models.DateField()
    total = models.PositiveIntegerField(default=0)

    def __str__(self):
        return 'Pedido ' + str(self.id) + ' - ' + self.cliente.usuario.username


class DetallePedido(models.Model):
    pedido = models.ForeignKey(Pedido, on_delete=models.CASCADE)
    componente = models.ForeignKey(Componente, on_delete=models.CASCADE)
    cantidad = models.PositiveIntegerField()
    precio_unitario = models.PositiveIntegerField()
    subtotal = models.PositiveIntegerField(default=0)

    def __str__(self):
        return self.componente.nombre + ' x ' + str(self.cantidad)


