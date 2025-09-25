from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Patient, Doctor, Appointment, ClinicalNote, Prescription, Bill


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'first_name', 'last_name', 'email']


class PatientSerializer(serializers.ModelSerializer):
    full_name = serializers.ReadOnlyField()
    
    class Meta:
        model = Patient
        fields = [
            'id', 'first_name', 'last_name', 'full_name', 'date_of_birth', 
            'gender', 'contact_number', 'address', 'email', 'emergency_contact',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['created_at', 'updated_at']


class DoctorSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    full_name = serializers.ReadOnlyField()
    
    class Meta:
        model = Doctor
        fields = [
            'id', 'user', 'full_name', 'specialization', 'qualifications',
            'license_number', 'experience_years', 'consultation_fee',
            'is_available', 'created_at', 'updated_at'
        ]
        read_only_fields = ['created_at', 'updated_at']


class DoctorCreateSerializer(serializers.ModelSerializer):
    username = serializers.CharField(write_only=True)
    password = serializers.CharField(write_only=True)
    first_name = serializers.CharField(write_only=True)
    last_name = serializers.CharField(write_only=True)
    email = serializers.EmailField(write_only=True)
    
    class Meta:
        model = Doctor
        fields = [
            'username', 'password', 'first_name', 'last_name', 'email',
            'specialization', 'qualifications', 'license_number',
            'experience_years', 'consultation_fee', 'is_available'
        ]
    
    def create(self, validated_data):
        # Create user first
        user_data = {
            'username': validated_data.pop('username'),
            'password': validated_data.pop('password'),
            'first_name': validated_data.pop('first_name'),
            'last_name': validated_data.pop('last_name'),
            'email': validated_data.pop('email'),
        }
        
        user = User.objects.create_user(**user_data)
        
        # Create doctor
        doctor = Doctor.objects.create(user=user, **validated_data)
        return doctor


class AppointmentSerializer(serializers.ModelSerializer):
    patient = PatientSerializer(read_only=True)
    doctor = DoctorSerializer(read_only=True)
    patient_id = serializers.IntegerField(write_only=True)
    doctor_id = serializers.IntegerField(write_only=True)
    
    class Meta:
        model = Appointment
        fields = [
            'id', 'patient', 'doctor', 'patient_id', 'doctor_id',
            'appointment_date', 'appointment_time', 'status', 'reason',
            'notes', 'created_at', 'updated_at'
        ]
        read_only_fields = ['created_at', 'updated_at']
    
    def create(self, validated_data):
        patient_id = validated_data.pop('patient_id')
        doctor_id = validated_data.pop('doctor_id')
        
        patient = Patient.objects.get(id=patient_id)
        doctor = Doctor.objects.get(id=doctor_id)
        
        appointment = Appointment.objects.create(
            patient=patient,
            doctor=doctor,
            **validated_data
        )
        return appointment


class ClinicalNoteSerializer(serializers.ModelSerializer):
    class Meta:
        model = ClinicalNote
        fields = [
            'id', 'appointment', 'diagnosis', 'treatment_plan',
            'follow_up_required', 'follow_up_date', 'created_at', 'updated_at'
        ]
        read_only_fields = ['created_at', 'updated_at']


class PrescriptionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Prescription
        fields = [
            'id', 'appointment', 'medication_name', 'dosage',
            'frequency', 'duration', 'instructions', 'created_at'
        ]
        read_only_fields = ['created_at']


class BillSerializer(serializers.ModelSerializer):
    total_amount = serializers.ReadOnlyField()
    
    class Meta:
        model = Bill
        fields = [
            'id', 'appointment', 'total_amount', 'status',
            'consultation_fee', 'additional_charges', 'created_at', 'updated_at'
        ]
        read_only_fields = ['created_at', 'updated_at', 'total_amount']