from rest_framework import generics
from .models import Comic, Editorial
from .serializers import ComicSerializer, EditorialSerializer

class EditorialList(generics.ListAPIView):
    queryset = Editorial.objects.all()
    serializer_class = EditorialSerializer

class ComicQuerysetMixin:
    def get_queryset(self):
        comics = Comic.objects.select_related('editorial')
        return comics.filter(disponible=True)

class ComicList(ComicQuerysetMixin, generics.ListAPIView):
    serializer_class = ComicSerializer

class ComicDetail(ComicQuerysetMixin, generics.RetrieveAPIView):
    serializer_class = ComicSerializer