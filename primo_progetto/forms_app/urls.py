from django.urls import path
from forms_app.views import contatti, listaContatti, elimina_contatto, modifica_contatto

app_name = "forms_app"
urlpatterns = [
    path('contattaci/', contatti, name="contatti"),
    path("lista_contatti/", listaContatti, name="lista_contatti"),
    path("modifica_contatto/<int:pk>/", modifica_contatto, name="modifica_contatto"),
    path("elimina_contatto/<int:pk>/", elimina_contatto, name="elimina_contatto"),
]