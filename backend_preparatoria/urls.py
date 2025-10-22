from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('profesores/', include('app_profesor.urls')), # URLs para profesores
    path('cursos/', include('app_curso.urls')),       # URLs para cursos
    path('', include('app_profesor.urls')),          # Redirección inicial a profesores
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)