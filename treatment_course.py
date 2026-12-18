
from treatment import Treatment
class TreatmentCourse:

    def __init__(self, course_id, start_date, status):

     if not isinstance(course_id, int) or course_id <= 0:
        raise ValueError("Course ID must be a positive number.")

     if not start_date.strip():
        raise ValueError("Start date cannot be empty.")

     if not status.strip():
        raise ValueError("Treatment course status cannot be empty.")

     self.__course_id = course_id
     self.__start_date = start_date
     self.__status = status
     
     self.__treatments = []

    # Getter methods
    def get_course_id(self):
        return self.__course_id

    def get_start_date(self):
        return self.__start_date

    def get_status(self):
        return self.__status

    def get_treatments(self):
        return list(self.__treatments)

    # Treatment course methods
    def start_course(self):
        if not self.__treatments:
          raise ValueError("A treatment course must have at least one treatment.")
        self.__status = "Active"

    def update_status(self, new_status):

     valid_statuses = ["Pending", "Active", "Completed", "Cancelled"]

     if new_status not in valid_statuses:
        raise ValueError("Invalid treatment course status.")

     self.__status = new_status
     print(f"Treatment course status updated to: {new_status}")
   
    # Add treatments to the course
    def add_treatment(self, treatment):

     if not isinstance(treatment, Treatment):
        raise ValueError("Only valid Treatment objects can be added.")

     self.__treatments.append(treatment)
     print("Treatment added to the treatment course.")