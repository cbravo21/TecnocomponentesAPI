from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static


urlpatterns = [
    path('', views.inicio, name='inicio'),
    path('nosotros', views.nosotros, name='nosotros'),
    path('registro/', views.registro, name='registro'),
    path('catalogo/', views.catalogo, name='catalogo'),
    path('comprar/<int:id>/', views.comprar, name='comprar'),
    path('pedidos/', views.mis_pedidos, name='mis_pedidos'),
    path('pedidos/<int:id>/', views.detalle_pedido, name='detalle_pedido'),
    path('componentes', views.componentes, name='componentes'),
    path('componentes/crear', views.crear, name='crear'),
    path('componentes/editar/<int:id>', views.editar, name='editar'),
    path('componentes/eliminar/<int:id>', views.eliminar, name='eliminar'),
    path('api/componentes/', views.componente_list, name='api_componentes'),
    path('api/componentes/<int:pk>/', views.componente_detail, name='api_componente_detalle'),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

