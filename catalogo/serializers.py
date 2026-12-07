from rest_framework import serializers
from .models import Comic, Editorial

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