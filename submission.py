
from abc import ABC, abstractmethod

# Implementor interface
class AppointmentSubmission(ABC):

    @abstractmethod
    def submit_request(self):
        pass


# Concrete Implementor 1
class OnlineSubmission(AppointmentSubmission):

    def submit_request(self):
        print("Appointment request submitted online successfully.")


# Concrete Implementor 2
class WalkInSubmission(AppointmentSubmission):

    def submit_request(self):
        print("Appointment request submitted at the hospital.")
