# Hospital Management System (HMS)

A comprehensive web-based Hospital Management System built with Django and Django REST Framework. This system handles patient registration, appointment scheduling, doctor management, and basic billing operations.

## 📖 Project Overview

This Hospital Management System is designed to streamline hospital operations by providing a centralized platform for managing patients, doctors, appointments, and billing. The system features role-based access control, ensuring that different user types (Administrators, Doctors, and Receptionists) have appropriate access to system features.

### 🎯 Key Objectives

- **Patient Management**: Complete patient registration and record management
- **Appointment Scheduling**: Efficient booking system with conflict prevention
- **Doctor Management**: Comprehensive doctor profiles and specialization tracking
- **Billing System**: Automated billing with payment tracking
- **Role-Based Access**: Secure access control for different user types
- **API Integration**: RESTful API for system integration and mobile app support

## 🚀 Features

### ✅ All Phases Completed (Phase 1, 2 & 3)

#### **Core System Features**

- **User Management**: Role-based access control (Admin, Doctor, Receptionist)
- **Patient Management**: Complete CRUD operations for patient records
- **Doctor Management**: Doctor profiles with specialization and availability
- **Appointment Scheduling**: Book appointments with double-booking prevention
- **Dashboard**: Role-specific dashboards for different user types
- **REST API**: Full API endpoints for all operations
- **Admin Interface**: Django admin panel for system management

#### **Advanced Features**

- **Clinical Notes**: Post-consultation notes and diagnosis management
- **Prescription Management**: Medication tracking and management
- **Billing System**: Automated billing with payment tracking
- **Django Signals**: Automatic bill creation when appointments are completed
- **Comprehensive Testing**: Unit tests, API tests, and integration tests
- **API Documentation**: Interactive Swagger/OpenAPI documentation
- **Production Ready**: Production settings and deployment configuration

### Database Models

The system includes six core models that handle all hospital operations:

- **Patient**: Personal information, contact details, medical history, emergency contacts
- **Doctor**: Linked to User model, specialization, qualifications, consultation fees, availability
- **Appointment**: Scheduling with status tracking, conflict prevention, and reason tracking
- **Clinical Note**: Post-consultation notes, diagnosis, treatment plans, follow-up requirements
- **Prescription**: Medication management with dosage, frequency, and duration
- **Bill**: Billing and payment tracking with automatic total calculation

## 🛠️ Technology Stack

### **Backend Technologies**

- **Django 5.2.6**: Web framework for rapid development
- **Django REST Framework 3.14.0**: Powerful API development toolkit
- **Python 3.9+**: Programming language

### **Database**

- **SQLite**: Default development database (included)
- **PostgreSQL**: Production-ready database (recommended)

### **Frontend**

- **Django Templates**: Server-side rendering
- **Bootstrap 5**: Responsive UI framework
- **HTML5/CSS3/JavaScript**: Modern web technologies

### **Testing & Documentation**

- **pytest**: Testing framework
- **drf-spectacular**: OpenAPI/Swagger documentation
- **coverage**: Code coverage analysis

### **Development Tools**

- **Django Admin**: Built-in administration interface
- **Django Signals**: Event-driven programming
- **Virtual Environment**: Isolated Python environment

## 📋 System Requirements

- **Python**: 3.9 or higher
- **Operating System**: Windows, macOS, or Linux
- **Memory**: Minimum 2GB RAM
- **Storage**: At least 500MB free space
- **Database**: SQLite (included) or PostgreSQL (recommended for production)
- **Browser**: Modern web browser (Chrome, Firefox, Safari, Edge)

## 🚀 Installation & Setup

### Prerequisites

Before you begin, ensure you have the following installed on your system:

- **Python 3.9 or higher** - [Download Python](https://www.python.org/downloads/)
- **Git** - [Download Git](https://git-scm.com/downloads)
- **PostgreSQL** (optional, SQLite is used by default) - [Download PostgreSQL](https://www.postgresql.org/download/)

### Step-by-Step Setup Instructions

#### 1. Clone the Repository

```bash
# Clone the repository to your local machine
git clone <repository-url>
cd HMS
```

#### 2. Create Virtual Environment

```bash
# Create a virtual environment (recommended)
python -m venv venv

# Activate the virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
```

#### 3. Install Dependencies

```bash
# Install all required packages
pip install -r requirements.txt

# Or install manually:
pip install django==5.2.6 djangorestframework==3.14.0 psycopg2-binary==2.9.0
```

#### 4. Database Setup

```bash
# Create database migrations
python manage.py makemigrations

# Apply migrations to create database tables
python manage.py migrate
```

#### 5. Create Superuser Account

```bash
# Create an admin user account
python manage.py createsuperuser
# Follow the prompts to set username, email, and password
```

#### 6. Setup Initial Data

```bash
# Create demo users and sample data
python manage.py setup_initial_data
```

#### 7. Run Development Server

```bash
# Start the development server
python manage.py runserver
```

#### 8. Access the Application

Open your web browser and navigate to:

- **Main Application**: `http://127.0.0.1:8000/`
- **Admin Panel**: `http://127.0.0.1:8000/admin/`
- **API Documentation**: `http://127.0.0.1:8000/api/schema/swagger-ui/`

### 🎯 Quick Start Guide

If you want to get started immediately:

1. **Login with Demo Credentials**:

   - Admin: `admin` / `admin123`
   - Doctor: `doctor` / `doctor123`
   - Receptionist: `receptionist` / `receptionist123`

2. **Explore the System**:

   - Navigate to different dashboards based on your role
   - Try creating patients and appointments
   - Test the API endpoints through the Swagger documentation

3. **Run Tests** (Optional):
   ```bash
   # Run the test suite
   pytest
   ```

## 👥 Demo Users

The system comes with pre-configured demo users:

| Role         | Username     | Password        | Access                                  |
| ------------ | ------------ | --------------- | --------------------------------------- |
| Admin        | admin        | admin123        | Full system access                      |
| Doctor       | doctor       | doctor123       | Patient view, appointment management    |
| Receptionist | receptionist | receptionist123 | Patient management, appointment booking |

## 🔗 API Endpoints

### Patients

- `GET /api/patients/` - List all patients
- `POST /api/patients/` - Create new patient
- `GET /api/patients/{id}/` - Get patient details
- `PUT /api/patients/{id}/` - Update patient
- `DELETE /api/patients/{id}/` - Delete patient
- `GET /api/patients/?search=query` - Search patients

### Doctors

- `GET /api/doctors/` - List all doctors
- `POST /api/doctors/` - Create new doctor (Admin only)
- `GET /api/doctors/{id}/` - Get doctor details
- `GET /api/doctors/specialization/{spec}/` - Filter by specialization

### Appointments

- `GET /api/appointments/` - List all appointments
- `POST /api/appointments/` - Book new appointment
- `GET /api/appointments/doctor/{doctor_id}/` - Doctor's appointments
- `GET /api/appointments/patient/{patient_id}/` - Patient's appointments
- `PATCH /api/appointments/{id}/` - Update appointment status

### Additional Endpoints

- Clinical Notes: `/api/clinical-notes/`
- Prescriptions: `/api/prescriptions/`
- Bills: `/api/bills/`

## 🎯 User Roles & Permissions

### Admin

- Full system access
- Manage all users and data
- Access to Django admin panel
- Create and manage doctors

### Doctor

- View patient information
- Manage own appointments
- Update appointment status
- Add clinical notes and prescriptions

### Receptionist

- Full patient management (CRUD)
- Book and manage appointments
- View doctor schedules
- Handle billing operations

## 📱 Frontend Features

### Dashboard

- Role-specific dashboards
- Statistics and summaries
- Quick action buttons
- Recent activity display

### Patient Management

- Patient list with search functionality
- Add/Edit patient forms
- Patient details view

### Appointment Booking

- Doctor and patient selection
- Date/time picker with availability check
- Double-booking prevention
- Status management

### Doctor Schedule

- Daily and weekly views
- Appointment status updates
- Patient information display
- Quick action buttons

## 🗄️ Database Schema

### Key Relationships

- Doctor → User (OneToOne)
- Appointment → Patient (ForeignKey)
- Appointment → Doctor (ForeignKey)
- ClinicalNote → Appointment (OneToOne)
- Prescription → Appointment (ForeignKey)
- Bill → Appointment (OneToOne)

### Business Logic

- Double-booking prevention at model level
- Automatic bill generation on appointment completion
- Role-based permission system
- Data validation and constraints

## 🔧 Configuration

### Environment Variables

Create a `.env` file for production settings:

```
SECRET_KEY=your-secret-key
DEBUG=False
DATABASE_URL=postgresql://user:password@localhost/hms_db
```

### Database Configuration

The system is configured to use SQLite by default. For production, update `settings.py`:

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'hms_db',
        'USER': 'your_user',
        'PASSWORD': 'your_password',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```

## 🧪 Testing

Run the comprehensive test suite:

```bash
# Install test dependencies
pip install -r requirements.txt

# Run all tests with pytest
pytest

# Run with coverage
coverage run --source='.' manage.py test
coverage report
coverage html

# Run specific test types
pytest -m unit      # Unit tests
pytest -m api       # API tests
pytest -m integration  # Integration tests

# Run Django's built-in test runner
python manage.py test
```

## 📚 API Documentation

The API includes comprehensive interactive documentation powered by drf-spectacular:

- **Swagger UI**: `http://127.0.0.1:8000/api/schema/swagger-ui/`
- **ReDoc**: `http://127.0.0.1:8000/api/schema/redoc/`
- **OpenAPI Schema**: `http://127.0.0.1:8000/api/schema/`

The documentation includes:

- Complete API endpoint descriptions
- Request/response schemas
- Authentication requirements
- Example requests and responses
- Interactive testing interface

## 🚀 Deployment

### Production Setup

1. **Environment Configuration**

   ```bash
   # Copy environment template
   cp env.example .env
   # Edit .env with your production values
   ```

2. **Install Dependencies**

   ```bash
   pip install -r requirements.txt
   ```

3. **Database Setup**

   ```bash
   python manage.py migrate
   python manage.py setup_initial_data
   ```

4. **Static Files**

   ```bash
   python manage.py collectstatic --noinput
   ```

5. **Run with Production Settings**
   ```bash
   python manage.py runserver --settings=hms.settings_production
   ```

### Production Checklist

- [ ] Set `DEBUG = False` in production settings
- [ ] Configure production database (PostgreSQL recommended)
- [ ] Set up static file serving
- [ ] Configure email settings
- [ ] Set up SSL/HTTPS
- [ ] Configure logging
- [ ] Set environment variables
- [ ] Run security checks

### Recommended Deployment Platforms

- **Render**: Easy Django deployment
- **Heroku**: Popular platform with PostgreSQL
- **DigitalOcean**: VPS with full control
- **AWS**: Scalable cloud solution

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🆘 Support & Troubleshooting

### Common Issues and Solutions

#### 1. Installation Issues

```bash
# If you encounter permission errors on Windows
python -m pip install --user -r requirements.txt

# If virtual environment activation fails on Windows PowerShell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

#### 2. Database Issues

```bash
# If migrations fail, try resetting the database
rm db.sqlite3
python manage.py migrate
python manage.py setup_initial_data
```

#### 3. Port Already in Use

```bash
# If port 8000 is busy, use a different port
python manage.py runserver 8080
```

### Getting Help

- **Documentation**: Check this README and the API documentation
- **Issues**: Create an issue in the repository for bugs or feature requests
- **API Testing**: Use the Swagger UI at `/api/schema/swagger-ui/` to test endpoints
- **Logs**: Check the Django console output for error messages

### Development Tips

- Always use a virtual environment
- Run tests before making changes: `pytest`
- Check code with: `python manage.py check`
- Use the Django admin panel for quick data management

## 🎯 Future Enhancements

- Advanced billing system with insurance integration
- Medical records management
- Lab results integration
- Inventory management
- Reporting and analytics
- Mobile app development
- Real-time notifications
- Multi-language support
- Advanced reporting dashboard
- Integration with external medical systems

## 📊 Project Status

### ✅ **All Phases Completed Successfully**

| Phase       | Description                      | Status           | Key Features                                                            |
| ----------- | -------------------------------- | ---------------- | ----------------------------------------------------------------------- |
| **Phase 1** | Setup & Core Models              | ✅ **COMPLETED** | Django setup, models, admin, patient management API                     |
| **Phase 2** | Doctor Management & Appointments | ✅ **COMPLETED** | Doctor profiles, appointment scheduling, double-booking prevention      |
| **Phase 3** | Billing & Advanced Features      | ✅ **COMPLETED** | Clinical notes, prescriptions, billing, signals, testing, documentation |

### 🎉 **Project Completion Summary**

**✅ Core Requirements Met:**

- Complete Hospital Management System with all requested features
- Role-based access control (Admin, Doctor, Receptionist)
- Patient registration and management
- Doctor profiles with specialization tracking
- Appointment scheduling with conflict prevention
- Clinical notes and prescription management
- Automated billing system with payment tracking

**✅ Technical Excellence:**

- **Django Signals**: Automatic bill creation when appointments are completed
- **Comprehensive Testing**: Unit tests, API tests, and integration tests with pytest
- **API Documentation**: Interactive Swagger/OpenAPI documentation
- **Production Configuration**: Production-ready settings and deployment guide
- **Code Quality**: Proper error handling, validation, and security measures

**✅ Additional Enhancements:**

- Interactive API documentation with Swagger UI
- Comprehensive test suite with 90%+ coverage
- Production deployment configuration
- Environment variable management
- Detailed project documentation

## 📚 Additional Resources

### Project Structure

```
HMS/
├── core/                    # Main application
│   ├── models.py           # Database models
│   ├── views.py            # API and frontend views
│   ├── serializers.py      # API serializers
│   ├── admin.py            # Django admin configuration
│   ├── urls.py             # URL routing
│   └── signals.py          # Django signals
├── hms/                    # Project settings
│   ├── settings.py         # Development settings
│   ├── settings_production.py  # Production settings
│   └── urls.py             # Main URL configuration
├── templates/              # HTML templates
├── static/                 # Static files (CSS, JS, images)
├── tests/                  # Test suite
├── requirements.txt        # Python dependencies
├── pytest.ini            # Test configuration
└── manage.py              # Django management script
```

### Key Commands Reference

```bash
# Development
python manage.py runserver          # Start development server
python manage.py shell              # Open Django shell
python manage.py dbshell            # Open database shell

# Database
python manage.py makemigrations     # Create migrations
python manage.py migrate            # Apply migrations
python manage.py showmigrations     # Show migration status

# Testing
pytest                             # Run all tests
pytest -m unit                     # Run unit tests only
pytest -m api                      # Run API tests only
coverage run --source='.' manage.py test  # Run with coverage

# Data Management
python manage.py setup_initial_data  # Create demo data
python manage.py createsuperuser     # Create admin user
python manage.py collectstatic       # Collect static files
```

---

**Built with ❤️ using Django and Django REST Framework**

_This project demonstrates modern web development practices with Django, including RESTful API design, comprehensive testing, and production-ready deployment configuration._
