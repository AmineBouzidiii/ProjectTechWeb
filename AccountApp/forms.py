from django import forms
from django.contrib.auth.forms import UserCreationForm

from AccountApp.models import Patient


class InscriptionForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = Patient
        fields = [
            'username',
            'first_name',
            'last_name',
            'email',
            'national_id',
            'phone',
            'birth_date',
        ]
        labels = {
            'first_name': 'First Name',
            'last_name': 'Last Name',
            'email': 'Email',
            'national_id': 'National ID',
            'phone': 'Phone Number',
            'username': 'Username',
            'birth_date': 'Birth Date',
        }
        widgets = {
            'first_name': forms.TextInput(attrs={'class': 'form-control'}),
            'last_name': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
            'national_id': forms.TextInput(attrs={'class': 'form-control'}),
            'phone': forms.TextInput(attrs={'class': 'form-control'}),
            'username': forms.TextInput(attrs={'class': 'form-control'}),
            'birth_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
        }
