from django.db import models

class Profesor(models.Model):
    nombre_profesor = models.CharField(max_length=100)
    apellido_profesor = models.CharField(max_length=100)
    correo_profesor = models.EmailField(unique=True)
    telefono = models.CharField(max_length=20, blank=True, null=True)
    especialidad = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.nombre_profesor} {self.apellido_profesor}"

    class Meta:
        verbose_name = "Profesor"
        verbose_name_plural = "Profesores"