from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # Подключаем все маршруты из приложения core
    # (логин, регистрация, лента и т.д. находятся там)
    path('', include('core.urls')),
]

# Добавляем поддержку медиа-файлов (картинок), когда DEBUG=True
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)