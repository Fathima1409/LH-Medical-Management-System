
class AppointmentManagementSystem:

    def __init__(self, system_name):
     if not system_name.strip():
      raise ValueError("System name cannot be empty.")

     self.__system_name = system_name

    def get_system_name(self):
        return self.__system_name

    def create_treatment_course(self, treatment_course):
        treatment_course.start_course()

        # Allocate a practitioner to the patient
    def allocate_practitioner(self, practitioner):
        practitioner.allocate_to_patient()

        # Retrieve medical records
    def retrieve_medical_records(self, medical_records):
        for record in medical_records:
         record.retrieve_record()

        # Print medical records
    def print_medical_records(self, medical_records):
        for record in medical_records:
         record.print_record()

    # Process a patient appointment request
    def request_appointment(self, patient, appointment_request,
                            treatment_course, practitioner, medical_records):

        print("\n--- Processing Appointment Request ---")

        # Create appointment request
        patient.request_appointment()
        appointment_request.create_request()

        # Start treatment course
        self.create_treatment_course(treatment_course)

        # Check practitioner availability
        if practitioner is not None:

            self.allocate_practitioner(practitioner)

            # Retrieve and print medical records
            self.retrieve_medical_records(medical_records)
            self.print_medical_records(medical_records)

            # Analyse medical history
            self.analyse_medical_history(medical_records)

            # Confirm appointment
            appointment_request.update_status("Confirmed")
            patient.confirm_appointment()

        else:
            appointment_request.update_status("Unavailable")
            patient.notify_unavailability()

    # Retrieve and analyse medical history
    def analyse_medical_history(self, medical_records):

        print("\n--- Analysing Medical History ---")

        for record in medical_records:
            print(f"Reviewing: {record.get_medical_history()}")

        print("Medical history analysis completed.")
