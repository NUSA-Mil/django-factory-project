from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

# ==========================================
# КАСТОМИЗАЦИЯ СТАНДАРТНОЙ АДМИНПАНЕЛИ ЗАВОДА
# ==========================================
admin.site.site_header = "Управление заводом «СтройМатЗавод»"  # Текст в шапке админки
admin.site.site_title = "Панель управления СтройМатЗавод"       # Заголовок во вкладке браузера
admin.site.index_title = "Администрирование баз данных и логистики" # Главный заголовок на посадочной странице

urlpatterns = [
    # Системная панель администратора
    path('admin/', admin.site.urls),
    
    # Главная маршрутизация приложения и нашей кастомной админки (dashboard)
    path('', include('materials.urls', namespace='materials')),
]

# Раздача статических и медиа-файлов в режиме отладки (DEBUG = True)
if settings.DEBUG:
    if settings.STATIC_URL:
        urlpatterns += static(settings.STATIC_URL, document_root=settings.STATICFILES_DIRS[0])
    if settings.MEDIA_URL:
        urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)