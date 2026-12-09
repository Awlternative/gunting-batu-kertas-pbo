from django.urls import path
from . import views

app_name = "game"

urlpatterns = [
    path("", views.home, name="home"),
    path("credits/", views.credits, name="credits"),
    path("level/", views.level, name="level"),
    path("play/", views.play, name="play"),
]