"""
DjangoWebProject1 URL Configuration
The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/2.1/topics/http/urls/
Examples:
Function views
    1. Add an import: from my_app import views
    2. Add a URL to urlpatterns: path('', views.home, name='home')
Class-based views
    1. Add an import: from other_app.views import Home
    2. Add a URL to urlpatterns: path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns: path('blog/', include('blog.urls'))
"""
# це головний файл маршрутизації url для всього проєкту
# сюди додаються всі кореневі шляхи (або підключаються urls.py з додатків)

# uncomment next two lines to enable admin:
from django.contrib import admin
from django.urls import path

urlpatterns = [
    # головний список маршрутів (urlpatterns) — саме сюди додаються шляхи
    # кожен елемент — це виклик path() або re_path() або include()

    # uncomment the next line to enable the admin:
    path('admin/', admin.site.urls),
    # шлях до вбудованої адмін-панелі django (/admin/)
    # за замовчуванням закоментовано
]