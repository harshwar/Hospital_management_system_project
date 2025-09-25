from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

# Create router for API endpoints
router = DefaultRouter()
router.register(r'patients', views.PatientViewSet)
router.register(r'doctors', views.DoctorViewSet)
router.register(r'appointments', views.AppointmentViewSet)
router.register(r'clinical-notes', views.ClinicalNoteViewSet)
router.register(r'prescriptions', views.PrescriptionViewSet)
router.register(r'bills', views.BillViewSet)

# API URLs
api_urlpatterns = [
    path('', include(router.urls)),
    path('doctors/specialization/<str:spec>/', views.DoctorViewSet.as_view({'get': 'specialization'})),
]

# Frontend URLs
frontend_urlpatterns = [
    path('', views.login_view, name='home'),  # Root URL redirects to login
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('patients/', views.patient_list, name='patient_list'),
    path('appointments/booking/', views.appointment_booking, name='appointment_booking'),
    path('doctor/schedule/', views.doctor_schedule, name='doctor_schedule'),
]

urlpatterns = [
    path('api/', include(api_urlpatterns)),
    path('', include(frontend_urlpatterns)),
]