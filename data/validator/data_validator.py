import json
import time
from urllib import response

from openai import APIError
from src.agent.agent import Agent
from utils.file_manager import FileManager

# data_validator_system_message = """
#     You are a data validation assistant. Your task is to validate the input data for the project health status reports.
#     The validation rules are as follows:
#     - Each item in the list must be a dictionary with the following keys:
#         - account_id: Must match the pattern "^ACC\\d+$"
#         - project_id: Must match the pattern "^PRJ\\d+$"
#         - predefined_health: Must be one of the following values: "Good", "Warning", "Critical"
#         - free_text_details: Must be a non-empty string
# """

data_validator_system_message = """
    You are a data validation assistant. Your task is to validate the input data for the project health status reports.
    The validation rules are as follows:
    All reports must comply with the following rules from the schema:
    {schema}
"""

validate_report_data_prompt = """
    Validate the list of project health status reports between {delimiters}:
    {delimiters}
    {data}
    {delimiters}

    Please ensure that the data adheres to the validation rules specified in the system message.
    
    If all the data are valid based on rules specified in the system, return a JSON object with the following structure:
    {delimiters}
    {{
        "total_records": <total number of records>
    }}
    {delimiters}
    
    If not all the data is valid based on rules specified in system message, return a JSON object with the following structure:
    {delimiters}
    {{
        "invalid_count": <number of invalid records>,
        "invalid_records": [
            {{
                "record_index": <index of the invalid record>,
                "record_data": <data of the invalid record>,
                "error": "<error message describing the validation issue>"
            }}
        ]
    }}
    {delimiters}
    """

class DataValidator:
    
    def __init__(self, schema: str):
        self.file_manager = FileManager()
        self.agent = Agent(system=data_validator_system_message.format(schema=schema))
    
    def validate_data(self, data_file_path: str, batch_size: int = 10):
        number_of_conflicts = 0
        total_records = 0
        print(f"Validating data from {data_file_path}...\n")
        
        if "json" in data_file_path:
            data = self.file_manager.get_data_from_json(data_file_path)
        elif "csv" in data_file_path:
            data = self.file_manager.get_data_from_csv(data_file_path)
        else:
            raise ValueError("Unsupported file type. Please provide a JSON or CSV file.")
        
        for record_index in range(0, len(data), batch_size):
            try:
                response = self.agent(message=validate_report_data_prompt.format(data=data[record_index:record_index + batch_size], delimiters="###"))
                
                json_response = json.loads(response)
                
                total_records += len(data[record_index:record_index + batch_size])
                
                if "invalid_count" in json_response:
                    number_of_conflicts += json_response["invalid_count"]
                            
                    for invalid_record in json_response["invalid_records"]:
                        print(f"Data: {invalid_record['record_data']}, \nError: {invalid_record['error']}\n")
                        
                    
            except Exception as e:
                print(f"Error processing records {record_index + 1} to {record_index + 1 + batch_size}: {e}")
            except APIError as api_error:
                if api_error.code == 429:
                    print("Rate limit exceeded. Retrying after a delay...")
                    time.sleep(60)  # Wait for a minute before retrying
                    
                    record_index -= batch_size
                    

        print(f"\nData validation completed. total records: {total_records}, conflicts found: {number_of_conflicts}.")

    def validate_batch(self, batch_size, data, record_index):
        
        response = self.agent(message=validate_report_data_prompt.format(data=data[record_index:record_index + batch_size], delimiters="###"))
                
        json_response = json.loads(response)
                
        if "invalid_count" in json_response:
            number_of_conflicts = json_response["invalid_count"]
                    
            for invalid_record in json_response["invalid_records"]:
                print(f"Data: {invalid_record['record_data']}, \nError: {invalid_record['error']}\n")
                
        return number_of_conflicts

    
        