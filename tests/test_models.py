import pytest
from django.core.exceptions import ValidationError
from django.utils import timezone
from core.models import Patient, Doctor, Appointment, Bill


@pytest.mark.unit
class TestPatientModel:
    def test_patient_creation(self):
        patient = Patient.objects.create(
            first_name='John',
            last_name='Doe',
            date_of_birth='1990-01-01',
            gender='M',
            contact_number='+1234567890',
            address='123 Test St'
        )
        assert patient.full_name == 'John Doe'
        assert str(patient) == 'John Doe'

    def test_patient_phone_validation(self):
        with pytest.raises(ValidationError):
            patient = Patient(
                first_name='John',
                last_name='Doe',
                date_of_birth='1990-01-01',
                gender='M',
                contact_number='invalid',
                address='123 Test St'
            )
            patient.full_clean()


@pytest.mark.unit
class TestDoctorModel:
    def test_doctor_creation(self, doctor_user):
        doctor = Doctor.objects.get(user=doctor_user)
        assert doctor.full_name == doctor_user.get_full_name()
        assert str(doctor) == f"Dr. {doctor_user.get_full_name()}"


@pytest.mark.unit
class TestAppointmentModel:
    def test_appointment_creation(self, appointment):
        assert appointment.status == 'SCHEDULED'
        assert str(appointment) == f"{appointment.patient.full_name} - {appointment.doctor.full_name} on {appointment.appointment_date} at {appointment.appointment_time}"

    def test_double_booking_prevention(self, doctor_user, patient):
        doctor = Doctor.objects.get(user=doctor_user)
        
        # Create first appointment
        appointment1 = Appointment.objects.create(
            patient=patient,
            doctor=doctor,
            appointment_date='2024-12-25',
            appointment_time='10:00:00',
            reason='Checkup 1'
        )
        
        # Try to create second appointment at same time
        with pytest.raises(ValidationError):
            appointment2 = Appointment(
                patient=patient,
                doctor=doctor,
                appointment_date='2024-12-25',
                appointment_time='10:00:00',
                reason='Checkup 2'
            )
            appointment2.full_clean()

    def test_past_appointment_validation(self, doctor_user, patient):
        doctor = Doctor.objects.get(user=doctor_user)
        
        with pytest.raises(ValidationError):
            appointment = Appointment(
                patient=patient,
                doctor=doctor,
                appointment_date='2020-01-01',  # Past date
                appointment_time='10:00:00',
                reason='Checkup'
            )
            appointment.full_clean()


@pytest.mark.unit
class TestBillModel:
    def test_bill_creation(self, appointment):
        bill = Bill.objects.create(
            appointment=appointment,
            consultation_fee=150.00,
            additional_charges=25.00
        )
        assert bill.total_amount == 175.00
        assert str(bill) == f"Bill for {appointment} - $175.00"
