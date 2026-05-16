from django.contrib import admin
from django.urls import path

from main.views import *

urlpatterns = [
    path('admin/', admin.site.urls),
    path('hello/', HelloAPIView.as_view()),
    path('actors/', ActorsAPIView.as_view()),
    path('movies/', MoviesAPIView.as_view()),
]
