from django.contrib import admin
from django.urls import path
from game.views import mulai_permainan

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', mulai_permainan, name='mulai_permainan'),
]
