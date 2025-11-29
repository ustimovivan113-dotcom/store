from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('', include('catalog.urls')),  # Главная на / (catalog home)
    path('admin/', admin.site.urls),
    # path('catalog/', include('catalog.urls')),  # Закомментировали старый
]