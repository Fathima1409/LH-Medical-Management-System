
class MedicalRecord:

    def __init__(self, record_id, record_date, treatment_category, medical_history):

     if not isinstance(record_id, int) or record_id <= 0:
        raise ValueError("Record ID must be a positive number.")

     if not record_date.strip():
        raise ValueError("Record date cannot be empty.")

     if not treatment_category.strip():
        raise ValueError("Treatment category cannot be empty.")

     if not medical_history.strip():
        raise ValueError("Medical history cannot be empty.")

     self.__record_id = record_id
     self.__record_date = record_date
     self.__treatment_category = treatment_category
     self.__medical_history = medical_history

    # Getter methods
    def get_record_id(self):
        return self.__record_id

    def get_record_date(self):
        return self.__record_date

    def get_treatment_category(self):
        return self.__treatment_category

    def get_medical_history(self):
        return self.__medical_history

    # Medical record methods
    def retrieve_record(self):
        print(f"Retrieving medical record: {self.__record_id}")

    def print_record(self):
        print("\n--- Medical Record ---")
        print(f"Record ID: {self.__record_id}")
        print(f"Date: {self.__record_date}")
        print(f"Treatment Category: {self.__treatment_category}")
        print(f"Medical History: {self.__medical_history}")
