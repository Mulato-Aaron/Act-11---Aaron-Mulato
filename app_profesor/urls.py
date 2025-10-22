from django.urls import path
from . import views

app_name = 'app_profesor'

urlpatterns = [
    path('', views.listar_profesores, name='listar_profesores'),
    path('<int:profesor_id>/', views.detalle_profesor, name='detalle_profesor'),
    path('crear/', views.crear_profesor, name='crear_profesor'),
    path('editar/<int:profesor_id>/', views.editar_profesor, name='editar_profesor'),
    path('borrar/<int:profesor_id>/', views.borrar_profesor, name='borrar_profesor'),
]