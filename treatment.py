
class Treatment:

    def __init__(self, treatment_id, treatment_name, treatment_date, treatment_details):

     if not isinstance(treatment_id, int) or treatment_id <= 0:
        raise ValueError("Treatment ID must be a positive number.")

     if not treatment_name.strip():
        raise ValueError("Treatment name cannot be empty.")

     if not treatment_date.strip():
        raise ValueError("Treatment date cannot be empty.")

     if not treatment_details.strip():
        raise ValueError("Treatment details cannot be empty.")

     self.__treatment_id = treatment_id
     self.__treatment_name = treatment_name
     self.__treatment_date = treatment_date
     self.__treatment_details = treatment_details

    # Getter methods
    def get_treatment_id(self):
        return self.__treatment_id

    def get_treatment_name(self):
        return self.__treatment_name

    def get_treatment_date(self):
        return self.__treatment_date

    def get_treatment_details(self):
        return self.__treatment_details

    # Treatment methods
    def view_treatment(self):
        print(f"Treatment: {self.__treatment_name}")

    def update_treatment(self, new_details):

     if not new_details.strip():
        raise ValueError("Treatment details cannot be empty.")

     self.__treatment_details = new_details
     print("Treatment details updated successfully.")
