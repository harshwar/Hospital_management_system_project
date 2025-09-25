from rest_framework import viewsets, status, filters
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, IsAdminUser
from django.contrib.auth.models import User, Group
from django.db.models import Q
from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
# Removed unused imports: JsonResponse, csrf_exempt, method_decorator, json

from .models import Patient, Doctor, Appointment, ClinicalNote, Prescription, Bill
from .serializers import (
    PatientSerializer, DoctorSerializer, DoctorCreateSerializer,
    AppointmentSerializer, ClinicalNoteSerializer, PrescriptionSerializer, BillSerializer
)


class PatientViewSet(viewsets.ModelViewSet):
    """ViewSet for Patient CRUD operations"""
    queryset = Patient.objects.all()
    serializer_class = PatientSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['first_name', 'last_name', 'contact_number', 'email']
    ordering_fields = ['first_name', 'last_name', 'created_at']
    ordering = ['last_name', 'first_name']
    
    def get_queryset(self):
        queryset = super().get_queryset()
        search = self.request.query_params.get('search', None)
        if search:
            queryset = queryset.filter(
                Q(first_name__icontains=search) |
                Q(last_name__icontains=search) |
                Q(contact_number__icontains=search) |
                Q(email__icontains=search)
            )
        return queryset


class DoctorViewSet(viewsets.ModelViewSet):
    """ViewSet for Doctor CRUD operations"""
    queryset = Doctor.objects.all()
    permission_classes = [IsAuthenticated]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['user__first_name', 'user__last_name', 'specialization', 'license_number']
    ordering_fields = ['user__first_name', 'user__last_name', 'specialization']
    ordering = ['user__last_name', 'user__first_name']
    
    def get_serializer_class(self):
        if self.action == 'create':
            return DoctorCreateSerializer
        return DoctorSerializer
    
    def get_permissions(self):
        if self.action in ['create', 'update', 'partial_update', 'destroy']:
            permission_classes = [IsAdminUser]
        else:
            permission_classes = [IsAuthenticated]
        return [permission() for permission in permission_classes]
    
    @action(detail=False, methods=['get'])
    def specialization(self, request, spec=None):
        """Filter doctors by specialization"""
        doctors = self.get_queryset().filter(specialization__icontains=spec)
        serializer = self.get_serializer(doctors, many=True)
        return Response(serializer.data)


class AppointmentViewSet(viewsets.ModelViewSet):
    """ViewSet for Appointment CRUD operations"""
    queryset = Appointment.objects.all()
    serializer_class = AppointmentSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [filters.OrderingFilter]
    ordering_fields = ['appointment_date', 'appointment_time', 'created_at']
    ordering = ['appointment_date', 'appointment_time']
    
    def get_queryset(self):
        queryset = super().get_queryset()
        doctor_id = self.request.query_params.get('doctor_id', None)
        patient_id = self.request.query_params.get('patient_id', None)
        
        if doctor_id:
            queryset = queryset.filter(doctor_id=doctor_id)
        if patient_id:
            queryset = queryset.filter(patient_id=patient_id)
            
        return queryset
    
    @action(detail=False, methods=['get'], url_path='doctor/(?P<doctor_id>[^/.]+)')
    def doctor_appointments(self, request, doctor_id=None):
        """Get appointments for a specific doctor"""
        appointments = self.get_queryset().filter(doctor_id=doctor_id)
        serializer = self.get_serializer(appointments, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'], url_path='patient/(?P<patient_id>[^/.]+)')
    def patient_appointments(self, request, patient_id=None):
        """Get appointments for a specific patient"""
        appointments = self.get_queryset().filter(patient_id=patient_id)
        serializer = self.get_serializer(appointments, many=True)
        return Response(serializer.data)
    
    def perform_create(self, serializer):
        # Check for double booking
        doctor = serializer.validated_data['doctor']
        appointment_date = serializer.validated_data['appointment_date']
        appointment_time = serializer.validated_data['appointment_time']
        
        existing = Appointment.objects.filter(
            doctor=doctor,
            appointment_date=appointment_date,
            appointment_time=appointment_time
        )
        
        if existing.exists():
            raise serializers.ValidationError("Doctor already has an appointment at this time.")
        
        serializer.save()


class ClinicalNoteViewSet(viewsets.ModelViewSet):
    """ViewSet for Clinical Note CRUD operations"""
    queryset = ClinicalNote.objects.all()
    serializer_class = ClinicalNoteSerializer
    permission_classes = [IsAuthenticated]


class PrescriptionViewSet(viewsets.ModelViewSet):
    """ViewSet for Prescription CRUD operations"""
    queryset = Prescription.objects.all()
    serializer_class = PrescriptionSerializer
    permission_classes = [IsAuthenticated]


class BillViewSet(viewsets.ModelViewSet):
    """ViewSet for Bill CRUD operations"""
    queryset = Bill.objects.all()
    serializer_class = BillSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [filters.OrderingFilter]
    ordering_fields = ['created_at', 'total_amount', 'status']
    ordering = ['-created_at']


# Frontend Views
def login_view(request):
    """Login page"""
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('dashboard')
        else:
            messages.error(request, 'Invalid username or password.')
    return render(request, 'login.html')


def logout_view(request):
    """Logout view"""
    logout(request)
    return redirect('login')


@login_required
def dashboard(request):
    """Main dashboard"""
    user = request.user
    
    # Get user groups to determine dashboard type
    if user.groups.filter(name='Admin').exists():
        return render(request, 'admin_dashboard.html')
    elif user.groups.filter(name='Doctor').exists():
        return render(request, 'doctor_dashboard.html')
    elif user.groups.filter(name='Receptionist').exists():
        return render(request, 'receptionist_dashboard.html')
    else:
        return render(request, 'dashboard.html')


@login_required
def patient_list(request):
    """Patient list view for receptionist"""
    return render(request, 'patient_list.html')


@login_required
def appointment_booking(request):
    """Appointment booking form"""
    return render(request, 'appointment_booking.html')


@login_required
def doctor_schedule(request):
    """Doctor schedule view"""
    return render(request, 'doctor_schedule.html')