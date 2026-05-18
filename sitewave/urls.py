from django.contrib import admin
from main.views import page_not_found
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('main.urls')),
    path('users/', include('users.urls', namespace='users')),
]
handler404 = page_not_found
from django.contrib import admin

admin.site.site_header = 'Панель управления Wave'
admin.site.site_title = 'Wave'
admin.site.index_title = 'Добро пожаловать в админ-панель Wave'


if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)