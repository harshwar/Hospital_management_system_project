from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.contrib.auth.models import User
from .models import Patient, Doctor, Appointment, ClinicalNote, Prescription, Bill


@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ['full_name', 'date_of_birth', 'gender', 'contact_number', 'created_at']
    list_filter = ['gender', 'created_at']
    search_fields = ['first_name', 'last_name', 'contact_number', 'email']
    readonly_fields = ['created_at', 'updated_at']
    ordering = ['last_name', 'first_name']


@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = ['full_name', 'specialization', 'license_number', 'is_available', 'created_at']
    list_filter = ['specialization', 'is_available', 'created_at']
    search_fields = ['user__first_name', 'user__last_name', 'specialization', 'license_number']
    readonly_fields = ['created_at', 'updated_at']
    ordering = ['user__last_name', 'user__first_name']


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ['patient', 'doctor', 'appointment_date', 'appointment_time', 'status', 'created_at']
    list_filter = ['status', 'appointment_date', 'doctor__specialization', 'created_at']
    search_fields = ['patient__first_name', 'patient__last_name', 'doctor__user__first_name', 'doctor__user__last_name']
    readonly_fields = ['created_at', 'updated_at']
    ordering = ['appointment_date', 'appointment_time']
    date_hierarchy = 'appointment_date'


@admin.register(ClinicalNote)
class ClinicalNoteAdmin(admin.ModelAdmin):
    list_display = ['appointment', 'follow_up_required', 'follow_up_date', 'created_at']
    list_filter = ['follow_up_required', 'created_at']
    search_fields = ['appointment__patient__first_name', 'appointment__patient__last_name']
    readonly_fields = ['created_at', 'updated_at']


@admin.register(Prescription)
class PrescriptionAdmin(admin.ModelAdmin):
    list_display = ['medication_name', 'appointment', 'dosage', 'frequency', 'created_at']
    list_filter = ['created_at']
    search_fields = ['medication_name', 'appointment__patient__first_name', 'appointment__patient__last_name']
    readonly_fields = ['created_at']


@admin.register(Bill)
class BillAdmin(admin.ModelAdmin):
    list_display = ['appointment', 'total_amount', 'status', 'created_at']
    list_filter = ['status', 'created_at']
    search_fields = ['appointment__patient__first_name', 'appointment__patient__last_name']
    readonly_fields = ['created_at', 'updated_at', 'total_amount']
