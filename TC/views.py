from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from datetime import date
from .models import Componente, Cliente, Pedido, DetallePedido
from .forms import ComponenteForm, RegistroForm

# imports django rest fmwk (api)
from rest_framework.response import Response
from rest_framework import status
from rest_framework.decorators import api_view
from .serializers import ComponenteSerializer

# Create your views here.

def inicio(request):
    return render(request, 'paginas/inicio.html')


def nosotros(request):
    return render(request, 'paginas/nosotros.html')


def componentes(request):
    if not request.user.is_staff:
        return redirect('inicio')
    componentes = Componente.objects.all()
    return render(request, 'componentes/index.html', {'componentes': componentes})


def crear(request):
    if not request.user.is_staff:
        return redirect('inicio')
    formulario = ComponenteForm(request.POST or None, request.FILES or None)

    if formulario.is_valid():
        formulario.save()
        return redirect('componentes')

    return render(request, 'componentes/crear.html', {'formulario': formulario})


def editar(request, id):
    if not request.user.is_staff:
        return redirect('inicio')
    componente = Componente.objects.get(id=id)
    formulario = ComponenteForm(request.POST or None, request.FILES or None, instance=componente)
    if formulario.is_valid() and request.POST:
        formulario.save()
        return redirect('componentes')
    return render(request, 'componentes/editar.html', {'formulario': formulario})


def eliminar(request, id):
    if not request.user.is_staff:
        return redirect('inicio')
    componente = Componente.objects.get(id=id)
    componente.delete()
    return redirect('componentes')

def registro(request):
    formulario = RegistroForm(request.POST or None)

    if formulario.is_valid():
        datos = formulario.cleaned_data

        usuario = User.objects.create_user(
            username=datos['username'],
            password=datos['password'],
            email=datos['email'],
            first_name=datos['first_name'],
            last_name=datos['last_name'],
        )

        Cliente.objects.create(
            usuario=usuario,
            rut=datos['rut'],
            telefono=datos['telefono'],
            direccion=datos['direccion'],
        )

        login(request, usuario)
        return redirect('inicio')

    return render(request, 'cuentas/registro.html', {'formulario': formulario})


def catalogo(request):
    componentes = Componente.objects.all()
    return render(request, 'tienda/catalogo.html', {'componentes': componentes})



@login_required
def comprar(request, id):
    componente = Componente.objects.get(id=id)
    error = ''

    if request.POST:
        cliente = Cliente.objects.filter(usuario=request.user).first()
        texto_cantidad = request.POST['cantidad']

        if cliente is None:
            error = 'Solo los clientes registrados pueden comprar.'
        elif not texto_cantidad.isdigit():
            error = 'Ingrese una cantidad válida.'
        else:
            cantidad = int(texto_cantidad)

            if cantidad < 1:
                error = 'La cantidad debe ser al menos 1.'
            elif cantidad > componente.stock:
                error = 'No hay suficiente stock. Disponibles: ' + str(componente.stock)
            else:
                total = componente.precio * cantidad

                pedido = Pedido.objects.create(
                    cliente=cliente,
                    fecha=date.today(),
                    total=total,
                )

                DetallePedido.objects.create(
                    pedido=pedido,
                    componente=componente,
                    cantidad=cantidad,
                    precio_unitario=componente.precio,
                    subtotal=total,
                )

                componente.stock = componente.stock - cantidad
                componente.save()


                return redirect('detalle_pedido', pedido.id)

    return render(request, 'tienda/comprar.html', {'componente': componente, 'error': error})



@login_required
def mis_pedidos(request):
    cliente = Cliente.objects.filter(usuario=request.user).first()
    pedidos = Pedido.objects.filter(cliente=cliente).order_by('-id')
    return render(request, 'tienda/mis_pedidos.html', {'pedidos': pedidos})


@login_required
def detalle_pedido(request, id):
    pedido = Pedido.objects.get(id=id)

    if pedido.cliente.usuario != request.user:
        return redirect('mis_pedidos')

    detalles = DetallePedido.objects.filter(pedido=pedido)
    return render(request, 'tienda/detalle_pedido.html', {'pedido': pedido, 'detalles': detalles})


# api

# sin id: GET=Listar todos . POST=Crear uno nuevo
@api_view(['GET','POST'])
def componente_list(request):
    if request.method == 'GET':
        componentes = Componente.objects.all()
        serializer = ComponenteSerializer(componentes, many=True)
        return Response(serializer.data)

    if request.method == 'POST':
        serializer = ComponenteSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET','PUT','DELETE'])
def componente_detail(request, pk):
    try:
        componente = Componente.objects.get(pk=pk)
    except Componente.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)

    if request.method == 'GET':
        serializer = ComponenteSerializer(componente)
        return Response(serializer.data)

    if request.method == 'PUT':
        serializer = ComponenteSerializer(componente, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    if request.method == 'DELETE':
        componente.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)    





