from django.urls import path
from . import api_views
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

urlpatterns = [
    path('editoriales/', api_views.EditorialList.as_view()),
    path('comics/', api_views.ComicList.as_view()),
    path('comics/<int:pk>/', api_views.ComicDetail.as_view()),
    path('token/', TokenObtainPairView.as_view()),
    path('token/refresh/', TokenRefreshView.as_view()),
    path('reservas/', api_views.ReservaList.as_view()),
    path('reservas/<int:pk>/', api_views.ReservaDetail.as_view()),
]