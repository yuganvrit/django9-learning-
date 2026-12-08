from django.urls import path 
from .views import LoginView, first_view, second_view
urlpatterns = [
    path('first/{int:id}', second_view),
    path('first/', first_view),
    path('login/', LoginView.as_view(), name='login'),
]