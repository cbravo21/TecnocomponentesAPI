from rest_framework import serializers
from .models import Componente


# El serializer convierte un Componente a JSON (para responder) y convierte los datos que llegan en un Componente (para guardar)
class ComponenteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Componente    
        fields = '__all__'      
