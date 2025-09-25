import pytest
from django.urls import reverse
from rest_framework.test import APIClient
from rest_framework import status
from core.models import Patient, Doctor, Appointment, Bill


@pytest.mark.api
class TestPatientAPI:
    def test_patient_list_requires_auth(self):
        client = APIClient()
        response = client.get('/api/patients/')
        assert response.status_code == status.HTTP_401_UNAUTHORIZED

    def test_patient_list_authenticated(self, admin_user):
        client = APIClient()
        client.force_authenticate(user=admin_user)
        response = client.get('/api/patients/')
        assert response.status_code == status.HTTP_200_OK

    def test_create_patient(self, admin_user):
        client = APIClient()
        client.force_authenticate(user=admin_user)
        
        data = {
            'first_name': 'Jane',
            'last_name': 'Smith',
            'date_of_birth': '1985-05-15',
            'gender': 'F',
            'contact_number': '+1234567890',
            'address': '456 Test Ave',
            'email': 'jane@test.com'
        }
        
        response = client.post('/api/patients/', data)
        assert response.status_code == status.HTTP_201_CREATED
        assert Patient.objects.filter(first_name='Jane').exists()

    def test_patient_search(self, admin_user, patient):
        client = APIClient()
        client.force_authenticate(user=admin_user)
        
        response = client.get('/api/patients/?search=John')
        assert response.status_code == status.HTTP_200_OK
        assert len(response.data['results']) >= 1


@pytest.mark.api
class TestDoctorAPI:
    def test_doctor_list_authenticated(self, admin_user):
        client = APIClient()
        client.force_authenticate(user=admin_user)
        response = client.get('/api/doctors/')
        assert response.status_code == status.HTTP_200_OK

    def test_create_doctor_admin_only(self, doctor_user):
        client = APIClient()
        client.force_authenticate(user=doctor_user)
        
        data = {
            'username': 'new_doctor',
            'password': 'testpass123',
            'first_name': 'New',
            'last_name': 'Doctor',
            'email': 'new@test.com',
            'specialization': 'Cardiology',
            'qualifications': 'MD',
            'license_number': 'DOC999',
            'consultation_fee': 200.00
        }
        
        response = client.post('/api/doctors/', data)
        assert response.status_code == status.HTTP_403_FORBIDDEN

    def test_create_doctor_as_admin(self, admin_user):
        client = APIClient()
        client.force_authenticate(user=admin_user)
        
        data = {
            'username': 'new_doctor',
            'password': 'testpass123',
            'first_name': 'New',
            'last_name': 'Doctor',
            'email': 'new@test.com',
            'specialization': 'Cardiology',
            'qualifications': 'MD',
            'license_number': 'DOC999',
            'consultation_fee': 200.00
        }
        
        response = client.post('/api/doctors/', data)
        assert response.status_code == status.HTTP_201_CREATED


@pytest.mark.api
class TestAppointmentAPI:
    def test_appointment_list_authenticated(self, admin_user):
        client = APIClient()
        client.force_authenticate(user=admin_user)
        response = client.get('/api/appointments/')
        assert response.status_code == status.HTTP_200_OK

    def test_create_appointment(self, admin_user, patient, doctor_user):
        client = APIClient()
        client.force_authenticate(user=admin_user)
        
        doctor = Doctor.objects.get(user=doctor_user)
        
        data = {
            'patient_id': patient.id,
            'doctor_id': doctor.id,
            'appointment_date': '2024-12-25',
            'appointment_time': '14:00:00',
            'reason': 'Follow-up appointment'
        }
        
        response = client.post('/api/appointments/', data)
        assert response.status_code == status.HTTP_201_CREATED

    def test_double_booking_prevention_api(self, admin_user, patient, doctor_user):
        client = APIClient()
        client.force_authenticate(user=admin_user)
        
        doctor = Doctor.objects.get(user=doctor_user)
        
        data = {
            'patient_id': patient.id,
            'doctor_id': doctor.id,
            'appointment_date': '2024-12-25',
            'appointment_time': '15:00:00',
            'reason': 'First appointment'
        }
        
        # Create first appointment
        response1 = client.post('/api/appointments/', data)
        assert response1.status_code == status.HTTP_201_CREATED
        
        # Try to create second appointment at same time
        response2 = client.post('/api/appointments/', data)
        assert response2.status_code == status.HTTP_400_BAD_REQUEST


@pytest.mark.api
class TestBillAPI:
    def test_bill_list_authenticated(self, admin_user):
        client = APIClient()
        client.force_authenticate(user=admin_user)
        response = client.get('/api/bills/')
        assert response.status_code == status.HTTP_200_OK

    def test_create_bill(self, admin_user, appointment):
        client = APIClient()
        client.force_authenticate(user=admin_user)
        
        data = {
            'appointment': appointment.id,
            'consultation_fee': 150.00,
            'additional_charges': 25.00,
            'status': 'PENDING'
        }
        
        response = client.post('/api/bills/', data)
        assert response.status_code == status.HTTP_201_CREATED
        assert response.data['total_amount'] == '175.00'
