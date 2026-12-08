from rest_framework import serializers
from .models import Comic, Editorial, Reserva
from django.core.exceptions import ValidationError as DjangoValidationError
from .forms import validar_rut



class ReservaSerializer(serializers.ModelSerializer):
    comic_titulo = serializers.CharField(source='comic.titulo', read_only=True)
    total = serializers.IntegerField(read_only=True)

    class Meta:
        model = Reserva
        fields = ['id', 'codigo', 'comic', 'comic_titulo', 'rut', 'cantidad',
                'total', 'nombre', 'correo', 'fecha']
        read_only_fields = ['codigo', 'nombre', 'correo', 'fecha']

    def validate_rut(self, valor):
        try:
            return validar_rut(valor)
        except DjangoValidationError as e:
            raise serializers.ValidationError(e.messages)

    def validate(self, datos):
        comic, cantidad = datos['comic'], datos['cantidad']
        if not comic.disponible:
            raise serializers.ValidationError({'comic': 'Este cómic no está disponible.'})
        if comic.stock == 0:
            raise serializers.ValidationError({'comic': 'Este cómic está agotado.'})
        if cantidad > comic.stock:
            raise serializers.ValidationError(
                {'cantidad': f'Solo hay {comic.stock} ejemplar(es) disponible(s).'})
        return datos


class EditorialSerializer(serializers.ModelSerializer):
    class Meta:
        model = Editorial
        fields = ['id', 'nombre']

class ComicSerializer(serializers.ModelSerializer):
    editorial = serializers.CharField(source='editorial.nombre', read_only=True)
    agotado = serializers.SerializerMethodField()
    portada = serializers.ImageField(read_only=True)

    class Meta:
        model = Comic
        fields = ['id', 'titulo', 'autor', 'editorial', 'tomo', 'tapa_dura',
                'precio', 'stock', 'agotado', 'disponible', 'portada']

    def get_agotado(self, obj):
        return obj.stock == 0
    
class ComicStaffSerializer(ComicSerializer):
    class Meta(ComicSerializer.Meta):
        read_only_fields = ['titulo', 'autor', 'tomo', 'tapa_dura']