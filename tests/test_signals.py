import pytest
from django.test import TestCase
from core.models import Appointment, Bill
from core.signals import create_bill_on_appointment_completion


@pytest.mark.unit
class TestSignals:
    def test_bill_creation_on_appointment_completion(self, appointment):
        # Initially no bill should exist
        assert not Bill.objects.filter(appointment=appointment).exists()
        
        # Change appointment status to COMPLETED
        appointment.status = 'COMPLETED'
        appointment.save()
        
        # Bill should be automatically created
        bill = Bill.objects.get(appointment=appointment)
        assert bill.consultation_fee == appointment.doctor.consultation_fee
        assert bill.status == 'PENDING'
        assert bill.total_amount == appointment.doctor.consultation_fee

    def test_no_duplicate_bill_creation(self, appointment):
        # Manually create a bill first
        Bill.objects.create(
            appointment=appointment,
            consultation_fee=100.00,
            additional_charges=0.00
        )
        
        # Change appointment status to COMPLETED
        appointment.status = 'COMPLETED'
        appointment.save()
        
        # Should still have only one bill
        bills = Bill.objects.filter(appointment=appointment)
        assert bills.count() == 1
