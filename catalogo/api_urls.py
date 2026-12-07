from django.urls import path
from . import api_views

urlpatterns = [
    path('editoriales/', api_views.EditorialList.as_view()),
    path('comics/', api_views.ComicList.as_view()),
    path('comics/<int:pk>/', api_views.ComicDetail.as_view()),
]