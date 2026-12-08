from rest_framework import generics
from .models import Comic, Editorial, Reserva
from .serializers import ComicSerializer, EditorialSerializer, ReservaSerializer, ComicStaffSerializer
from rest_framework.exceptions import ValidationError
from rest_framework.permissions import IsAdminUser, IsAuthenticated

class ReservaQuerysetMixin:
    permission_classes = [IsAuthenticated]
    serializer_class = ReservaSerializer

    def get_queryset(self):
        return (Reserva.objects.filter(usuario=self.request.user)
                .select_related('comic').order_by('-fecha'))

class ReservaList(ReservaQuerysetMixin, generics.ListCreateAPIView):
    def perform_create(self, serializer):
        serializer.save(usuario=self.request.user)

class ReservaDetail(ReservaQuerysetMixin, generics.RetrieveAPIView):
    pass

class EditorialList(generics.ListAPIView):
    queryset = Editorial.objects.all()
    serializer_class = EditorialSerializer

class ComicQuerysetMixin:
    def get_queryset(self):
        comics = Comic.objects.select_related('editorial')
        if self.request.user.is_authenticated and self.request.user.is_staff:
            return comics
        return comics.filter(disponible=True)

class ComicList(ComicQuerysetMixin, generics.ListAPIView):
    serializer_class = ComicSerializer

    def get_queryset(self):
        comics = super().get_queryset()
        editorial = self.request.query_params.get('editorial', '').strip()
        buscar = self.request.query_params.get('buscar', '').strip()
        if editorial:
            if not editorial.isdigit():
                raise ValidationError({'editorial': 'Debe ser un id numérico.'})
            comics = comics.filter(editorial_id=editorial)
        if buscar:
            comics = comics.filter(titulo__icontains=buscar)
        return comics

class ComicDetail(ComicQuerysetMixin, generics.RetrieveUpdateAPIView):
    http_method_names = ['get', 'patch', 'head', 'options']

    def get_permissions(self):
        if self.request.method == 'PATCH':
            return [IsAdminUser()]
        return super().get_permissions()

    def get_serializer_class(self):
        if self.request.method == 'PATCH':
            return ComicStaffSerializer
        return ComicSerializer