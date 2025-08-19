from django.http import HttpResponse
from django.urls import path

def index(_):
    return HttpResponse("OK — Django in Docker, Postgres online, Nginx done.")

urlpatterns = [
    path("", index),
]
