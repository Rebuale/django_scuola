from django.shortcuts import render, get_object_or_404,redirect
from .forms import FormContatto
from .models import Contatto
from django.http import HttpResponse
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib.auth.decorators import login_required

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

@login_required(login_url="/accounts/login")
def modifica_contatto(request, pk):
    contatto = get_object_or_404(Contatto, id=pk)
    if request.method == "GET": #prima chiamata get per caricare il form
        form = FormContatto(instance=contatto) #al costruttore del form passo il contatto prelevato dal db
    if request.method == "POST": #seconda chiamata post per modificare il contatto
        form = FormContatto(request.POST, instance=contatto) #ora passo oltre al contatto prelevato dal db anche i dati modificati
        if form.is_valid():
            form.save()
            return redirect('forms_app:lista_contatti') # url che reindirizza alla pagina lista_contatti.html

    context={'form': form, 'contatto': contatto}
    return render(request, 'forms_app/modifica_contatto.html', context)

#decoratore che permette di cancellare il contatto solo ad un utente admin
@staff_member_required(login_url="/accounts/login")
def elimina_contatto(request, pk):
    contatto = get_object_or_404(Contatto, id=pk)
    if request.method == "POST": # vuol dire che l'utente ha inviato il form che conferma l'eliminazione
        contatto.delete() #elimina il contatto dal database
        return redirect('forms_app:lista_contatti')
    context= {'contatto': contatto}
    return render(request, 'forms_app/elimina_contatto.html',context)