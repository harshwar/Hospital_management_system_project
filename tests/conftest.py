import pytest
from django.test import Client
from django.contrib.auth.models import User, Group
from core.models import Patient, Doctor, Appointment


@pytest.fixture
def client():
    return Client()


@pytest.fixture
def admin_user():
    user = User.objects.create_user(
        username='admin',
        email='admin@test.com',
        password='testpass123',
        is_staff=True,
        is_superuser=True
    )
    return user


@pytest.fixture
def doctor_user():
    user = User.objects.create_user(
        username='doctor',
        email='doctor@test.com',
        password='testpass123'
    )
    doctor = Doctor.objects.create(
        user=user,
        specialization='General Medicine',
        qualifications='MD',
        license_number='DOC001',
        consultation_fee=150.00
    )
    return user


@pytest.fixture
def patient():
    return Patient.objects.create(
        first_name='John',
        last_name='Doe',
        date_of_birth='1990-01-01',
        gender='M',
        contact_number='+1234567890',
        address='123 Test St',
        email='john@test.com'
    )


@pytest.fixture
def appointment(doctor_user, patient):
    doctor = Doctor.objects.get(user=doctor_user)
    return Appointment.objects.create(
        patient=patient,
        doctor=doctor,
        appointment_date='2024-12-25',
        appointment_time='10:00:00',
        reason='Regular checkup',
        status='SCHEDULED'
    )
