from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Appointment, Bill


@receiver(post_save, sender=Appointment)
def create_bill_on_appointment_completion(sender, instance, created, **kwargs):
    """
    Automatically create a bill when an appointment status is changed to 'COMPLETED'
    """
    if instance.status == 'COMPLETED':
        # Check if bill already exists for this appointment
        bill, created = Bill.objects.get_or_create(
            appointment=instance,
            defaults={
                'consultation_fee': instance.doctor.consultation_fee,
                'additional_charges': 0.00,
                'status': 'PENDING'
            }
        )
        if created:
            print(f"Bill created for appointment {instance.id}: ${bill.total_amount}")
