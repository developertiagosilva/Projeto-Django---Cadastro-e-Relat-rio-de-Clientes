from django.urls import path
from . import views


urlpatterns = [
    path("formulario/", views.form_manual, name="formulario_manual"),
    path("relatorio/", views.relatorio, name="relatorio"),
]


