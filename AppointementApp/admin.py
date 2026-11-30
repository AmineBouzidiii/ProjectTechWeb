from django.contrib import admin
from AccountApp.models import Doctor
from .models import Appointement
from django.utils import timezone
from datetime import timedelta

class DateAppointmentFilter(admin.SimpleListFilter):
    title = 'date du rdv'
    parameter_name = 'filter'
    def lookups(self, request, model_admin):
        return [('today','Today'),('upcoming','Upcoming App'),('week','This Week')]
    def queryset(self, request, queryset):
        today = timezone.now().date()
        if self.value() == 'today':
            return queryset.filter(appointement_date=today)
        elif self.value() == 'upcoming':
            return queryset.filter(appointement_date__gt=today)
        elif self.value() == 'week':
            week_start = today - timedelta(days=today.weekday())
            week_end = week_start + timedelta(days=6)
            return queryset.filter(appointement_date__range=(week_start, week_end))
        return queryset

class DoctorPerso(admin.StackedInline):
    
    readonly_fields = ("created_at", "update_at")
@admin.register(Appointement)
class AppointmentAdminPers(admin.ModelAdmin):
   list_display = ("id", "reason", "status", "duration_minutes", "appointement_date", "doctor", "patient")
   list_filter = ("status", "appointement_date", "doctor", "patient", DateAppointmentFilter)  
   list_editable = ("status", "duration_minutes", "appointement_date")
   search_fields = ("reason", "doctor__username", "patient__username")  
   list_per_page = 2
   ordering = ("-appointement_date",)
   fieldsets = (
      ('description', {
      'fields': ('reason', 'prescription', 'status')
      }),
     ('date + duration',{
      'fields' : ('appointement_date', 'duration_minutes')

     }),
     ('doctor + patient',{
      'fields' : ('doctor', 'patient')
     }) 
     )
   readonly_fields = ("created_at", "update_at")

