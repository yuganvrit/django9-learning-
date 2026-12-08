from django.urls import path 
from .views import CreateGetCustomerView, CustomerDetailView, CreateGetOrderView, OrderDetailView,CreateGetDoctorView,CreateGetPatientView


urlpatterns = [
    path('customers/', CreateGetCustomerView.as_view(), name='create_get_customer'),
    path('customers/<int:id>/', CustomerDetailView.as_view(), name='customer_detail'),
    path('orders/', CreateGetOrderView.as_view(), name='create_get_order'),
    path('orders/<int:id>/', OrderDetailView.as_view(), name='get_order_detail'),
    path('doctors/', CreateGetDoctorView.as_view(), name='get_create_doctor'),
    path('patients/', CreateGetPatientView.as_view(), name='get_create_patient'),
]