from src.agent.agent import Agent
from utils.file_manager import FileManager

data_validator_system_message = """
    You are a data validation assistant. Your task is to validate the input data for the project health status reports.
    The validation rules are as follows:
    - Each item in the list must be a dictionary with the following keys:
        - account_id: Must match the pattern "^ACC\\d+$"
        - project_id: Must match the pattern "^PRJ\\d+$"
        - predefined_health: Must be one of the following values: "Good", "Warning", "Critical"
        - free_text_details: Must be a non-empty string
"""

validate_report_data_prompt = """
    Validate the following list of project health status reports:
    {data}

    Please ensure that the data adheres to the validation rules specified in the system message.
    If the data is valid, return "Valid". If it is invalid, return a record which is not valid and reason why it is not valid.
"""

class DataValidator:
    file_manager = FileManager()
    agent = Agent(system=data_validator_system_message)
    
    def validate_data(self, data_file_path: str, batch_size: int = 10):
        number_of_conflicts = 0
        total_records = 0
        print(f"Validating data from {data_file_path}...")
        
        data = self.file_manager.get_data_from_json(data_file_path)
        
        for record_index in range(0, len(data), batch_size):
            response = self.agent(message=validate_report_data_prompt.format(data=data[record_index:record_index + 10]))
            total_records += len(data[record_index:record_index + 10])
            
            if response != "Valid":
                print(f"Validation error: {response}")  
                number_of_conflicts += 1
            else:
                print(f"Records {record_index + 1} to {record_index + 10} are valid.")

        print(f"\nData validation completed. total records: {total_records}, conflicts found: {number_of_conflicts}.")

    
        