from django.shortcuts import render, get_object_or_404, redirect
from .models import Profesor
from .forms import ProfesorForm

def listar_profesores(request):
    profesores = Profesor.objects.all()
    return render(request, 'listar_profesores.html', {'profesores': profesores})

def detalle_profesor(request, profesor_id):
    profesor = get_object_or_404(Profesor, id=profesor_id)
    return render(request, 'detalle_profesor.html', {'profesor': profesor})

def crear_profesor(request):
    if request.method == 'POST':
        form = ProfesorForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('app_profesor:listar_profesores')
    else:
        form = ProfesorForm()
    return render(request, 'formulario_profesor.html', {'form': form, 'titulo': 'Crear Profesor'})

def editar_profesor(request, profesor_id):
    profesor = get_object_or_404(Profesor, id=profesor_id)
    if request.method == 'POST':
        form = ProfesorForm(request.POST, instance=profesor)
        if form.is_valid():
            form.save()
            return redirect('app_profesor:detalle_profesor', profesor_id=profesor.id)
    else:
        form = ProfesorForm(instance=profesor)
    return render(request, 'formulario_profesor.html', {'form': form, 'titulo': 'Editar Profesor'})

def borrar_profesor(request, profesor_id):
    profesor = get_object_or_404(Profesor, id=profesor_id)
    if request.method == 'POST':
        profesor.delete()
        return redirect('app_profesor:listar_profesores')
    return render(request, 'confirmar_borrar_profesor.html', {'profesor': profesor})