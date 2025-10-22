from django.db import models
from app_profesor.models import Profesor # Importar el modelo Profesor

class Curso(models.Model):
    nombre_curso = models.CharField(max_length=100)
    descripcion = models.TextField(blank=True)
    duracion_horas = models.IntegerField(help_text="Duración en horas")
    fecha_inicio = models.DateField()
    fecha_fin = models.DateField()
    id_profesor = models.ForeignKey(Profesor, on_delete=models.SET_NULL, null=True, blank=True, related_name='cursos_impartidos')

    def __str__(self):
        return self.nombre_curso

    class Meta:
        verbose_name = "Curso"
        verbose_name_plural = "Cursos"