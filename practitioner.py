
from abc import ABC, abstractmethod

# Parent abstract class
class Practitioner(ABC):

    def __init__(self, practitioner_id, name, speciality):

     if not isinstance(practitioner_id, int) or practitioner_id <= 0:
        raise ValueError("Practitioner ID must be a positive number.")

     if not name.strip():
        raise ValueError("Practitioner name cannot be empty.")

     if not speciality.strip():
        raise ValueError("Practitioner speciality cannot be empty.")

     self.__practitioner_id = practitioner_id
     self.__name = name
     self.__speciality = speciality

    # Getter methods
    def get_practitioner_id(self):
        return self.__practitioner_id

    def get_name(self):
        return self.__name

    def get_speciality(self):
        return self.__speciality

    # Common practitioner methods
    def allocate_to_patient(self):
        print(f"{self.__name} has been allocated to the patient.")

    def view_treatment_details(self):
        print(f"Displaying treatment details for {self.__name}.")

    # Abstract method
    @abstractmethod
    def provide_service(self):
        pass


# Child class 1
class Surgeon(Practitioner):

    def provide_service(self):
        print("Surgeon is providing surgical services.")

    def perform_operation(self):
        print("Surgeon is performing an operation.")


# Child class 2
class Consultant(Practitioner):

    def provide_service(self):
        print("Consultant is providing medical consultation.")

    def give_consultation(self):
        print("Consultant is giving a consultation.")
