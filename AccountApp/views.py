from django.shortcuts import render
from django.http import HttpResponse
from django.views.generic import ListView
from .models import Doctor
from django.http import Http404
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