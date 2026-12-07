from django import forms

from AppointementApp.models import Appointement


class AppointementForm(forms.ModelForm):
    class Meta:
        model = Appointement
        fields = ['appointement_date', 'reason']
        labels = {
            'appointement_date': 'Date du rendez-vous',
            'reason': 'Motif du rendez-vous',
        }
        widgets = {
            'appointement_date': forms.DateInput(attrs={'type': 'date'}, format='%Y-%m-%d'),
            'reason': forms.Textarea(attrs={'rows': 4}),
        }
