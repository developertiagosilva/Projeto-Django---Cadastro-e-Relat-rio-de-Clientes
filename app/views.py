from django.shortcuts import render

#Envia dados para o banco de dados
from .models import Cliente


# Create your views here.


def form_manual(request):
    return render(request, "app/formulario_manual.html")


def form_manual(request):
    if request.method == 'POST':
        Cliente.objects.create(
            nome=request.POST.get('nome'),
            email=request.POST.get('email'),
            telefone=request.POST.get('telefone'),
            nascimento=request.POST.get('nascimento')
        )
    return render(request, 'app/formulario_manual.html')

def relatorio(request):
    clientes = Cliente.objects.all()

    return render(
        request, 'app/relatorio.html',{ 'clientes':clientes }
    )