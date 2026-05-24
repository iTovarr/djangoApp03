from django.shortcuts import render, redirect
from django.db.models import Sum
from .forms import PreguntaForm, CandidatoForm
from .models import Pregunta, Candidato

# Vista para crear la Pregunta
def crear_pregunta(request):
    if request.method == "POST":
        form = PreguntaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('crear_opcion') # Al guardar, vamos a añadir candidatos
    else:
        form = PreguntaForm()
    return render(request, 'retos/crear_pregunta.html', {'form': form})

# Vista para crear los Candidatos (Opciones)
def crear_opcion(request):
    if request.method == "POST":
        form = CandidatoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('crear_opcion') # Permite seguir agregando candidatos
    else:
        form = CandidatoForm()
    return render(request, 'retos/crear_opcion.html', {'form': form})

# Vista de Resultados (Reto 3)
def resultados(request):
    candidatos = Candidato.objects.all()
    # Calculamos el total de votos de todos los candidatos
    total_votos = candidatos.aggregate(Sum('votos'))['votos__sum'] or 0
    
    # Añadimos el cálculo del porcentaje a cada candidato en memoria
    for c in candidatos:
        if total_votos > 0:
            c.porcentaje = (c.votos / total_votos) * 100
        else:
            c.porcentaje = 0
            
    return render(request, 'retos/resultados.html', {
        'candidatos': candidatos,
        'total_votos': total_votos
    })
