from django.test import TestCase

from AccountApp.forms import InscriptionForm
from AccountApp.models import Patient


class InscriptionFormTests(TestCase):
    def test_form_uses_patient_fields_and_user_creation_password_fields(self):
        form = InscriptionForm()

        self.assertIn('national_id', form.fields)
        self.assertIn('phone', form.fields)
        self.assertIn('password1', form.fields)
        self.assertIn('password2', form.fields)
        self.assertNotIn('address', form.fields)
        self.assertNotIn('phone_number', form.fields)

    def test_save_creates_patient_with_hashed_password(self):
        form = InscriptionForm(data={
            'username': 'patient1',
            'first_name': 'Pat',
            'last_name': 'Example',
            'email': 'pat@example.com',
            'national_id': '12345678',
            'phone': '12345678',
            'birth_date': '2000-01-01',
            'password1': 'A-strong-password-2026',
            'password2': 'A-strong-password-2026',
        })

        self.assertTrue(form.is_valid(), form.errors)
        patient = form.save()

        self.assertIsInstance(patient, Patient)
        self.assertTrue(patient.check_password('A-strong-password-2026'))

# Create your tests here.
