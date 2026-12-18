

from patient import Patient
from appointment import AppointmentRequest
from practitioner import Surgeon, Consultant
from treatment import Treatment
from treatment_course import TreatmentCourse
from medical_record import MedicalRecord
from appointment_system import AppointmentManagementSystem
from submission import OnlineSubmission, WalkInSubmission

# Create the patient
patient = Patient(
    101,
    "Aisha Mohammed",
    "15-06-1998",
    "0501234567"
)

# Create an online appointment request
submission = WalkInSubmission()
appointment = AppointmentRequest(
    501,
    "08-12-2026",
    "Pending",
    submission
)

# Create a practitioner
practitioner = Surgeon(
    201,
    "Dr. Ahmed",
    "General Surgery"
)

# Create a treatment course
course = TreatmentCourse(
    301,
    "08-12-2026",
    "Pending"
)

# Create treatments
treatment1 = Treatment(
    401,
    "Initial Consultation",
    "08-12-2026",
    "Initial patient examination"
)

treatment2 = Treatment(
    402,
    "Medical Examination",
    "08-12-2026",
    "General health assessment"
)

# Add treatments to the treatment course
course.add_treatment(treatment1)
course.add_treatment(treatment2)

# Create medical records
record1 = MedicalRecord(
    601,
    "12-05-2025",
    "Consultation",
    "Previous general consultation"
)

record2 = MedicalRecord(
    602,
    "20-08-2025",
    "Examination",
    "Previous medical examination"
)

medical_records = [record1, record2]

# Create the appointment management system
system = AppointmentManagementSystem("LH Medical Management System")

# Process the appointment
print("\n========================================")
print("    LH MEDICAL MANAGEMENT SYSTEM")
print("========================================")

system.request_appointment(
    patient,
    appointment,
    course,
    practitioner,
    medical_records
)

