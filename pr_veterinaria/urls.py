from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path

from app_mascotas import views as mascotas_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', mascotas_views.inicio, name='inicio'),
    path('clientes/', include('app_clientes.urls')),
    path('mascotas/', include('app_mascotas.urls')),
]

if settings.DEBUG:
    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT,
    )
