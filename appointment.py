
class AppointmentRequest:

 def __init__(self, request_id, request_date, request_status, submission):

    if not isinstance(request_id, int) or request_id <= 0:
        raise ValueError("Request ID must be a positive number.")

    if not request_date.strip():
        raise ValueError("Request date cannot be empty.")

    if not request_status.strip():
        raise ValueError("Request status cannot be empty.")

    if submission is None:
        raise ValueError("Submission method must be provided.")

    self.__request_id = request_id
    self.__request_date = request_date
    self.__request_status = request_status
    self.__submission = submission

    # Getter methods
 def get_request_id(self):
        return self.__request_id

 def get_request_date(self):
        return self.__request_date

 def get_request_status(self):
        return self.__request_status

    # Appointment request methods
 def create_request(self):
        self.__submission.submit_request()
        print(f"Appointment request {self.__request_id} has been created.")

 def update_status(self, new_status):

    valid_statuses = ["Pending", "Confirmed", "Unavailable", "Cancelled"]

    if new_status not in valid_statuses:
        raise ValueError("Invalid appointment status.")

    self.__request_status = new_status
    print(f"Appointment request status updated to: {new_status}")
 
 def change_submission_method(self, submission):
        self.__submission = submission
