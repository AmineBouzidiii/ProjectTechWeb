from django.urls import include, path
from .views import ListDoctorView, ListPatient, MesRdv, PatientCreationView, UpdateRDV, doctor_detail, DeleteAppointementView, PatientViewSet, SpecialityViewSet
from .views import home
from django.contrib.auth.views import LoginView, LogoutView
from rest_framework import routers



router = routers.DefaultRouter()
router.register(r'specialities', SpecialityViewSet, basename='speciality')
router.register(r'patients', PatientViewSet, basename='patient')



urlpatterns = [
    path('home/<str:name>/', home, name='home'),
    path('doctors/', ListDoctorView.as_view(), name='doctor_list'),
    path('doctors/<int:doctor_id>/', doctor_detail, name='doctor_detail'),
    path('patients', ListPatient.as_view(), name='patient_list'),
    path('patients/<int:pk>/update/', UpdateRDV.as_view(), name='rdv_patient_form'),
    path('patients/<int:user_id>/rdv/', MesRdv.as_view(), name='ListRendezVousByPatient'),
    path('patients/<int:pk>/delete/', DeleteAppointementView.as_view(), name='delete_appointement'),
    path('login/', LoginView.as_view(template_name='login_form.html'), name='login'),
    path('logout/', LogoutView.as_view(template_name='logout_form.html'), name='logout'),
    path('register/', PatientCreationView.as_view(), name='register'),  
    path('api/', include(router.urls)),


]
