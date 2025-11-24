from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('cards.urls')),    # Главная
    path('auth/', include('accounts.urls')), # Авторизация
    path('gacha/', include('gacha.urls')),   # Открытие карт
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)