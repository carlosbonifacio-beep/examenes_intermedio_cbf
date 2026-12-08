from django.urls import path
from . import views

app_name = "restaurante"

urlpatterns = [
    path("platos/", views.lista_platos, name="lista_platos"),
]