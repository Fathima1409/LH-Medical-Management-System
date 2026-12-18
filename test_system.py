import unittest
from patient import Patient
from appointment import AppointmentRequest
from treatment import Treatment
from treatment_course import TreatmentCourse
from appointment_system import AppointmentManagementSystem
from submission import OnlineSubmission, WalkInSubmission

class TestPatient(unittest.TestCase):

    def test_valid_patient(self):
        patient = Patient(101, "Aisha", "2000-05-15", "0501234567")
        self.assertEqual(patient.get_patient_id(), 101)

    def test_invalid_patient_id(self):
        with self.assertRaises(ValueError):
            Patient(-1, "Aisha", "2000-05-15", "0501234567")

    def test_empty_patient_name(self):
        with self.assertRaises(ValueError):
            Patient(101, "", "2000-05-15", "0501234567")


class TestAppointmentRequest(unittest.TestCase):

    def test_valid_appointment_status(self):
        appointment = AppointmentRequest(
            501, "2026-12-16", "Pending", OnlineSubmission()
        )
        appointment.update_status("Confirmed")
        self.assertEqual(appointment.get_request_status(), "Confirmed")

    def test_invalid_appointment_status(self):
        appointment = AppointmentRequest(
            501, "2026-12-16", "Pending", OnlineSubmission()
        )
        with self.assertRaises(ValueError):
            appointment.update_status("Invalid")


class TestTreatmentCourse(unittest.TestCase):

    def test_valid_course_status(self):
        course = TreatmentCourse(301, "2026-12-16", "Pending")
        course.update_status("Completed")
        self.assertEqual(course.get_status(), "Completed")

    def test_invalid_course_status(self):
        course = TreatmentCourse(301, "2026-12-16", "Pending")
        with self.assertRaises(ValueError):
            course.update_status("Invalid")

    def test_invalid_treatment(self):
        course = TreatmentCourse(301, "2026-12-16", "Pending")
        with self.assertRaises(ValueError):
            course.add_treatment("Invalid Treatment")

    def test_empty_treatment_course(self):
        course = TreatmentCourse(301, "2026-12-16", "Pending")
        with self.assertRaises(ValueError):
            course.start_course()

    def test_valid_treatment_course(self):
        course = TreatmentCourse(301, "2026-12-16", "Pending")
        treatment = Treatment(401, "Consultation", "2026-12-16", "General checkup")
        course.add_treatment(treatment)
        course.start_course()
        self.assertEqual(course.get_status(), "Active")


class TestTreatment(unittest.TestCase):

    def test_empty_treatment_details(self):
        treatment = Treatment(401, "Consultation", "2026-12-16", "General checkup")
        with self.assertRaises(ValueError):
            treatment.update_treatment("")


class TestAppointmentSystem(unittest.TestCase):

    def test_empty_system_name(self):
        with self.assertRaises(ValueError):
            AppointmentManagementSystem("")