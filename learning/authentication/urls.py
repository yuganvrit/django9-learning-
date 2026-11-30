from django.urls import path
from .views import first_view,second_view,login

urlpatterns = [
    path('first/{int:id}', second_view),
    path('first/', first_view),
    path('login/', login),
]