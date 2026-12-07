from django.shortcuts import render
from django.http import HttpResponse
from django.views.generic import ListView, UpdateView, DeleteView

from AppointementApp.forms import AppointementForm
from .models import Doctor, Patient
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
def doctor_detail(request, doctor_id):
    try:
     doctor = Doctor.objects.get(id=doctor_id)
     liss=doctor.appointements.all()
    except Doctor.DoesNotExist:
        raise Http404("Doctor not found")
    return render(request, 'doctor_detail.html', {'doc': doctor, 'liste': liss})
class ListDoctorView(ListView):
    model = Doctor
    template_name = 'doctor_list.html'
    context_object_name = 'doctors'
class ListPatient(ListView):
    model = Patient
    template_name = 'patient_list.html'
    context_object_name = 'patients'
class MesRdv(ListView):
    context_object_name = 'listRDV'
    template_name = 'ListRendezVousByPatient.html'
    def get_queryset(self):
        self.patient = get_object_or_404(Patient, pk=self.kwargs['user_id'])
        return (Appointement.objects.filter(patient=self.patient).select_related('doctor'))
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['patient'] = self.patient
        return context

class UpdateRDV(UpdateView):
    model = Appointement
    form_class = AppointementForm
    #fields = ['appointement_date','status']
    template_name = 'rdv_patient_form.html'
    def get_success_url(self):
        return reverse_lazy(
            'ListRendezVousByPatient',
            kwargs={'user_id': self.object.patient_id},
        )
class DeleteAppointementView(DeleteView):
    model = Appointement
    template_name = 'delete_appointement.html'
    def get_success_url(self):
        return reverse_lazy(
            'ListRendezVousByPatient',
            kwargs={'user_id': self.object.patient_id},
        )