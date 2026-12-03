from django.shortcuts import render
from django.shortcuts import render

def registro(request):
    return render(request, 'registro_clientes.html')

def veterinarios(request):
    return render(request, 'veterinarios.html')
