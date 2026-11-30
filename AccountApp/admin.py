from django.contrib import admin

from AppointementApp.models import Appointement
from .models import Doctor, Patient, Specialty, User
from django.contrib.auth.admin import UserAdmin
# Register your models here.
#admin.site.register([User, Specialty, Doctor, Patient])
@admin.register(User)
class userAdminPerso(UserAdmin):
    add_fieldsets = UserAdmin.add_fieldsets + (('Informations',{'fields': ('email', 'first_name', 'last_name')}))

class AppointementStackedInline(admin.TabularInline):
    model = Appointement
    extra = 1
    verbose_name = "Appointement"
    verbose_name_plural = "Appointements"   

class DoctorPersoClass(admin.ModelAdmin):
    inlines= [AppointementStackedInline]
    def save_model (self,request,obj,form,change):
        if not change:
            obj.set_password(obj.password)
        return super().save_model(request,obj,form,change)
admin.site.register(Doctor, DoctorPersoClass)
admin.site.register(Patient)
admin.site.register(Specialty)
