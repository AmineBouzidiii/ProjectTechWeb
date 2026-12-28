from datetime import date

from django.test import TestCase
from django.urls import reverse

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


class SpecialityApiTests(TestCase):
    def test_specialities_api_list_route_is_available(self):
        response = self.client.get(reverse('speciality-list'))

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), [])


class PatientApiTests(TestCase):
    def test_patients_api_returns_patients(self):
        Patient.objects.create(
            username='patient-api',
            national_id='87654321',
            phone='12345678',
            birth_date=date(2000, 1, 1),
        )

        response = self.client.get(reverse('patient-list'))

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()[0]['national_id'], '87654321')

# Create your tests here.
