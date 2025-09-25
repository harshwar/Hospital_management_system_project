from django.core.management.base import BaseCommand
from django.contrib.auth.models import User, Group, Permission
from django.contrib.contenttypes.models import ContentType
from core.models import Doctor, Patient, Appointment


class Command(BaseCommand):
    help = 'Set up initial data for the Hospital Management System'

    def handle(self, *args, **options):
        self.stdout.write('Setting up initial data...')
        
        # Create user groups
        self.create_groups()
        
        # Create demo users
        self.create_demo_users()
        
        # Create demo data
        self.create_demo_data()
        
        self.stdout.write(
            self.style.SUCCESS('Successfully set up initial data!')
        )

    def create_groups(self):
        """Create user groups and assign permissions"""
        self.stdout.write('Creating user groups...')
        
        # Create groups
        admin_group, created = Group.objects.get_or_create(name='Admin')
        doctor_group, created = Group.objects.get_or_create(name='Doctor')
        receptionist_group, created = Group.objects.get_or_create(name='Receptionist')
        
        # Get content types
        patient_ct = ContentType.objects.get_for_model(Patient)
        doctor_ct = ContentType.objects.get_for_model(Doctor)
        appointment_ct = ContentType.objects.get_for_model(Appointment)
        
        # Admin permissions (all permissions)
        admin_permissions = Permission.objects.filter(
            content_type__in=[patient_ct, doctor_ct, appointment_ct]
        )
        admin_group.permissions.set(admin_permissions)
        
        # Doctor permissions (view and change appointments, view patients)
        doctor_permissions = Permission.objects.filter(
            content_type__in=[patient_ct, appointment_ct],
            codename__in=['view_patient', 'view_appointment', 'change_appointment']
        )
        doctor_group.permissions.set(doctor_permissions)
        
        # Receptionist permissions (full patient management, appointment management)
        receptionist_permissions = Permission.objects.filter(
            content_type__in=[patient_ct, appointment_ct],
            codename__in=[
                'add_patient', 'change_patient', 'delete_patient', 'view_patient',
                'add_appointment', 'change_appointment', 'delete_appointment', 'view_appointment'
            ]
        )
        receptionist_group.permissions.set(receptionist_permissions)
        
        self.stdout.write('User groups created successfully!')

    def create_demo_users(self):
        """Create demo users for testing"""
        self.stdout.write('Creating demo users...')
        
        # Create admin user
        admin_user, created = User.objects.get_or_create(
            username='admin',
            defaults={
                'first_name': 'System',
                'last_name': 'Administrator',
                'email': 'admin@hms.com',
                'is_staff': True,
                'is_superuser': True
            }
        )
        if created:
            admin_user.set_password('admin123')
            admin_user.save()
            admin_user.groups.add(Group.objects.get(name='Admin'))
            self.stdout.write('Admin user created: admin/admin123')
        
        # Create doctor user
        doctor_user, created = User.objects.get_or_create(
            username='doctor',
            defaults={
                'first_name': 'John',
                'last_name': 'Smith',
                'email': 'doctor@hms.com'
            }
        )
        if created:
            doctor_user.set_password('doctor123')
            doctor_user.save()
            doctor_user.groups.add(Group.objects.get(name='Doctor'))
            
            # Create doctor profile
            Doctor.objects.create(
                user=doctor_user,
                specialization='General Medicine',
                qualifications='MD, Internal Medicine',
                license_number='DOC001',
                experience_years=10,
                consultation_fee=150.00
            )
            self.stdout.write('Doctor user created: doctor/doctor123')
        
        # Create receptionist user
        receptionist_user, created = User.objects.get_or_create(
            username='receptionist',
            defaults={
                'first_name': 'Jane',
                'last_name': 'Doe',
                'email': 'receptionist@hms.com'
            }
        )
        if created:
            receptionist_user.set_password('receptionist123')
            receptionist_user.save()
            receptionist_user.groups.add(Group.objects.get(name='Receptionist'))
            self.stdout.write('Receptionist user created: receptionist/receptionist123')

    def create_demo_data(self):
        """Create demo patients and appointments"""
        self.stdout.write('Creating demo data...')
        
        # Create demo patients
        patients_data = [
            {
                'first_name': 'Alice',
                'last_name': 'Johnson',
                'date_of_birth': '1985-03-15',
                'gender': 'F',
                'contact_number': '+1234567890',
                'email': 'alice.johnson@email.com',
                'address': '123 Main St, City, State 12345'
            },
            {
                'first_name': 'Bob',
                'last_name': 'Wilson',
                'date_of_birth': '1978-07-22',
                'gender': 'M',
                'contact_number': '+1234567891',
                'email': 'bob.wilson@email.com',
                'address': '456 Oak Ave, City, State 12345'
            },
            {
                'first_name': 'Carol',
                'last_name': 'Brown',
                'date_of_birth': '1992-11-08',
                'gender': 'F',
                'contact_number': '+1234567892',
                'email': 'carol.brown@email.com',
                'address': '789 Pine Rd, City, State 12345'
            }
        ]
        
        for patient_data in patients_data:
            patient, created = Patient.objects.get_or_create(
                first_name=patient_data['first_name'],
                last_name=patient_data['last_name'],
                defaults=patient_data
            )
            if created:
                self.stdout.write(f'Created patient: {patient.full_name}')
        
        # Create additional doctors
        doctors_data = [
            {
                'username': 'dr_sarah',
                'first_name': 'Sarah',
                'last_name': 'Davis',
                'email': 'sarah.davis@hms.com',
                'specialization': 'Cardiology',
                'qualifications': 'MD, Cardiology',
                'license_number': 'DOC002',
                'experience_years': 8,
                'consultation_fee': 200.00
            },
            {
                'username': 'dr_mike',
                'first_name': 'Michael',
                'last_name': 'Johnson',
                'email': 'michael.johnson@hms.com',
                'specialization': 'Pediatrics',
                'qualifications': 'MD, Pediatrics',
                'license_number': 'DOC003',
                'experience_years': 12,
                'consultation_fee': 175.00
            }
        ]
        
        for doctor_data in doctors_data:
            user, created = User.objects.get_or_create(
                username=doctor_data['username'],
                defaults={
                    'first_name': doctor_data['first_name'],
                    'last_name': doctor_data['last_name'],
                    'email': doctor_data['email']
                }
            )
            if created:
                user.set_password('doctor123')
                user.save()
                user.groups.add(Group.objects.get(name='Doctor'))
                
                Doctor.objects.create(
                    user=user,
                    specialization=doctor_data['specialization'],
                    qualifications=doctor_data['qualifications'],
                    license_number=doctor_data['license_number'],
                    experience_years=doctor_data['experience_years'],
                    consultation_fee=doctor_data['consultation_fee']
                )
                self.stdout.write(f'Created doctor: {user.get_full_name()}')
        
        self.stdout.write('Demo data created successfully!')
