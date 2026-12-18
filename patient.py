
class Patient:

 def __init__(self, patient_id, name, date_of_birth, contact_number):

    if not isinstance(patient_id, int) or patient_id <= 0:
        raise ValueError("Patient ID must be a positive number.")

    if not name.strip():
        raise ValueError("Patient name cannot be empty.")

    if not date_of_birth.strip():
        raise ValueError("Date of birth cannot be empty.")

    if not contact_number.isdigit() or not 7 <= len(contact_number) <= 15:
        raise ValueError("Please enter a valid contact number.")

    self.__patient_id = patient_id
    self.__name = name
    self.__date_of_birth = date_of_birth
    self.__contact_number = contact_number

    # Getter methods
 def get_patient_id(self):
    return self.__patient_id

 def get_name(self):
    return self.__name

 def get_date_of_birth(self):
    return self.__date_of_birth

 def get_contact_number(self):
    return self.__contact_number

    # Patient actions
 def request_appointment(self):
    print(f"{self.__name} has requested an appointment.")

 def view_medical_history(self):
    print(f"Displaying medical history for {self.__name}.")

 def notify_unavailability(self):
    print(f"No practitioner is currently available for {self.__name}.")

 def confirm_appointment(self):
    print(f"Appointment confirmed for {self.__name}.")
