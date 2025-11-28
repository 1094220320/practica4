from django.urls import path
from . import views

urlpatterns = [
    path("home/", views.saludo,),
    path("hello/", views.hola, name="principal"),
    path("chao/", views.chao, name ="secundario"),
]