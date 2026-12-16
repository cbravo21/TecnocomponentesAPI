from django.contrib import admin
from .models import Componente, Cliente, Pedido, DetallePedido


# Register your models here.

class ComponenteAdmin(admin.ModelAdmin):
    list_display = ('id', 'nombre', 'marca', 'categoria', 'precio', 'stock', 'fecha_ingreso')
    search_fields = ('nombre', 'marca')
    list_filter = ('categoria', 'marca')
    list_editable = ('precio', 'stock')
    ordering = ('-fecha_ingreso',)


admin.site.register(Componente, ComponenteAdmin)


admin.site.site_header = 'Administración TecnoComponentes'
admin.site.site_title = 'TecnoComponentes'
admin.site.index_title = 'Panel de la tienda'

class ClienteAdmin(admin.ModelAdmin):
    list_display = ('id', 'usuario', 'rut', 'telefono', 'direccion')
    search_fields = ('rut',)


class PedidoAdmin(admin.ModelAdmin):
    list_display = ('id', 'cliente', 'fecha', 'total')
    list_filter = ('fecha',)
    ordering = ('-fecha',)


class DetallePedidoAdmin(admin.ModelAdmin):
    list_display = ('id', 'pedido', 'componente', 'cantidad', 'precio_unitario', 'subtotal')


admin.site.register(Cliente, ClienteAdmin)
admin.site.register(Pedido, PedidoAdmin)
admin.site.register(DetallePedido, DetallePedidoAdmin)


