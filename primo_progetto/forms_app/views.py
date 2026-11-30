from django.shortcuts import render, get_object_or_404
from .forms import FormContatto
from .models import Contatto
from django.http import HttpResponse

# Create your views here.
def contatti(request):
    #quando da i dati
    if request.method == "POST":
        form = FormContatto(request.POST)
        if form.is_valid():
            #form.cleaned_data[nome_campo] per accedere ai dati del form sotto forma di stringa python
            print("Il form è valido")
            print("Nome: ", form.cleaned_data["nome"])
            print("Cognome: ", form.cleaned_data["cognome"])
            print("Email: ", form.cleaned_data["email"])
            print("Contenuto: ", form.cleaned_data["contenuto"])
            print("Salvo il contatto nel DB")
            nuovo_contatto = form.save()
            print("new_post: ", nuovo_contatto)
            print(nuovo_contatto.nome)
            print(nuovo_contatto.cognome)
            print(nuovo_contatto.email)
            print(nuovo_contatto.contenuto)
            #ringraziamenti
            return HttpResponse("<h1>Grazie per avrci contattato</h1>")
            
    else:
        form = FormContatto()
    context = {"form":form}
    return render(request, "forms_app/contatti.html", context)

def listaContatti(request):
    contatti = Contatto.objects.all()
    context = {"contatti": contatti}
    return render(request, "forms_app/lista_contatti.html", context)