from django.shortcuts import render
from django.http import HttpResponse
from django.views.generic import ListView, UpdateView, DeleteView, CreateView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.decorators import login_required
from rest_framework import viewsets as ViewSet

from AccountApp.forms import InscriptionForm
from AccountApp.serializers import PatientSerializer, SpecialitySerializer
from AppointementApp.forms import AppointementForm
from .models import Doctor, Patient, Specialty
from AppointementApp.models import Appointement
from django.http import Http404
from django.shortcuts import get_object_or_404
from django.urls import reverse_lazy
# Create your views here.
def home(request,name):
    return HttpResponse(f"hello {name}")
'''
def ListDoctor(request):
    list=Doctor.objects.all()
    return render(request,'doctor_list.html',{'doctors':list})
'''
@login_required
def doctor_detail(request, doctor_id):
    try:
     doctor = Doctor.objects.get(id=doctor_id)
     liss=doctor.appointements.all()
    except Doctor.DoesNotExist:
        raise Http404("Doctor not found")
    return render(request, 'doctor_detail.html', {'doc': doctor, 'liste': liss})
class ListDoctorView(LoginRequiredMixin, ListView):
    model = Doctor
    template_name = 'doctor_list.html'
    context_object_name = 'doctors'
class ListPatient(LoginRequiredMixin, ListView):
    model = Patient
    template_name = 'patient_list.html'
    context_object_name = 'patients'
class MesRdv(LoginRequiredMixin, ListView):
    context_object_name = 'listRDV'
    template_name = 'ListRendezVousByPatient.html'
    def get_queryset(self):
        self.patient = get_object_or_404(Patient, pk=self.kwargs['user_id'])
        return (Appointement.objects.filter(patient=self.patient).select_related('doctor'))
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['patient'] = self.patient
        return context

class UpdateRDV(LoginRequiredMixin, UpdateView):
    model = Appointement
    form_class = AppointementForm
    #fields = ['appointement_date','status']
    template_name = 'rdv_patient_form.html'
    def get_success_url(self):
        return reverse_lazy(
            'ListRendezVousByPatient',
            kwargs={'user_id': self.object.patient_id},
        )
class DeleteAppointementView(LoginRequiredMixin, DeleteView):
    model = Appointement
    template_name = 'delete_appointement.html'
    def get_success_url(self):
        return reverse_lazy(
            'ListRendezVousByPatient',
            kwargs={'user_id': self.object.patient_id},
        )
class PatientCreationView(CreateView):
    model = Patient
    form_class = InscriptionForm
    template_name = 'patient_form.html'
    success_url = reverse_lazy('login')  


    
class SpecialityViewSet(ViewSet.ModelViewSet):
    queryset = Specialty.objects.all()
    serializer_class = SpecialitySerializer
class PatientViewSet(ViewSet.ModelViewSet):
    queryset = Patient.objects.all()
    serializer_class = PatientSerializer