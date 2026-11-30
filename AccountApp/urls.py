from django.urls import path
from .views import ListDoctorView, doctor_detail
from .views import home

urlpatterns = [
    path('home/<str:name>/', home, name='home'),
    path('doctors/', ListDoctorView.as_view(), name='doctor_list'),
    path('doctors/<int:doctor_id>/', doctor_detail, name='doctor_detail'),
]
