from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    # Панель администратора
    path('admin/', admin.site.urls),
    
    # Главная маршрутизация приложения (используем пространство имен)
    path('', include('materials.urls', namespace='materials')),
]

# Раздача статических и медиа-файлов в режиме отладки (DEBUG = True)
if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATICFILES_DIRS[0])
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)