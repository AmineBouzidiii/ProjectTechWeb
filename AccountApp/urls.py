from django.urls import path
from .views import ListDoctorView, ListPatient, MesRdv, UpdateRDV, doctor_detail, DeleteAppointementView
from .views import home

urlpatterns = [
    path('home/<str:name>/', home, name='home'),
    path('doctors/', ListDoctorView.as_view(), name='doctor_list'),
    path('doctors/<int:doctor_id>/', doctor_detail, name='doctor_detail'),
    path('patients', ListPatient.as_view(), name='patient_list'),
    path('patients/<int:pk>/update/', UpdateRDV.as_view(), name='rdv_patient_form'),
    path('patients/<int:user_id>/rdv/', MesRdv.as_view(), name='ListRendezVousByPatient'),
    path('patients/<int:pk>/delete/', DeleteAppointementView.as_view(), name='delete_appointement'),
    
]
