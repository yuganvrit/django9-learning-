from django.urls import path
from .views import organization_view,organization_detail_view


urlpatterns = [
    path('org/', organization_view, name='create_organization'),
    path('org/<int:id>/', organization_detail_view, name='organization_detail_view'),
]