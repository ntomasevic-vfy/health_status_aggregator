import datetime
import json
import time

from src.agent.agent import Agent
from utils.file_manager import FileManager

system_message = """
    You are a data generator tasked with creating synthetic project health report data that closely emulates real-world scenarios. Each record should contain:
    - account_id: Required unique identifier (e.g., "ACC001").
    - project_id: Required unique project identifier (e.g., "PRJ001").
    - predefined_health: Required, one of "Good", "Warning", or "Critical".
    - free_text_details: A variable-length description. Include a mix of:
        - Clear, direct statements (e.g., "On schedule and under budget").
        - Ambiguous or conflicting comments (e.g., "Delayed vendor input despite positive client feedback").
        - Contradictory statements (e.g., "Overall healthy but facing timeline risks").
        - Occasional typographical errors and incomplete sentences.

    All the parameters should be included in the generated data.
    Ensure the dataset contains realistic variability, edge cases, and diverse language. Provide the output in both CSV and JSON formats, along with a metadata document describing the schema, field types, and value ranges.
"""

generate_reports = """
        Generate {num_of_reports} project health reports in JSON format. Reports are described in the system message.
        Make sure to generate {num_of_ivalid_reports} of reports:
        - with missing required parameters like account_id, project_id or predefined_health.
        - with free_text_details that contain typos, incomplete sentences, or conflicting information.
        
        Ensure that the generated data is diverse, realistic, and includes edge cases.
        Each generated report must be unique and must not duplicate or reuse any previously generated data, values, or examples.
    """
    
def convert_json_to_csv(data, include_header=True):
    return f"""
        Convert data from JSON to CSV file type.
        {
            "Include header in the CSV file." if include_header else "Do not include header in the CSV file."
        }

        <data>
        {data}
        </data>
    """

def generate_metadata(file_type: str):
    return f"""
        Generate metadata document for the project health status report described in the system message.
        The metadata should include:
        - Schema: A description of the fields in the report.
        - Field types: The data types for each field (e.g., string, integer, date).
        - Value ranges: The acceptable values for each field, including any constraints or formats.
        The metadata should be well-structured and formatted as a JSON or CSV file, depending on the `file_type` parameter.
        The metadata should be comprehensive and detailed, providing all necessary information for understanding the data structure and constraints.
        Provide metadata in {file_type} file type.
    """

class PBIDataGenerator:
    agent = Agent(system=system_message)
    file_manager = FileManager()
        
    def generate_data(self, num_of_reports = 1000, batch_size = 20, output_directrory: str = None):
        json_data_list = []
        csv_file_data = ""
        
        print("Data generation started...")
        
        batch_list = self.__generate_batches(num_of_reports, batch_size)
        
        start_time = time.time()
        
        for idx, batch in enumerate(batch_list):
            try:
                response = self.agent(message=generate_reports.format(num_of_reports=batch, num_of_ivalid_reports=batch // 10))

                json_data_list += json.loads(response)
                
                csv_data = self.__convert_json_to_csv(response, include_header=True if idx == 0 else False)
                csv_file_data += f"""{csv_data}\n"""
                
                print(f"Batch {idx + 1}/{len(batch_list)} completed.")
            except json.JSONDecodeError as e:
                print(f"JSON decoding error: {e}")
                print(f"Error in response data or converting data, skipping this batch. \n Response:\n{response}\nConverted CSV:\n{csv_data}")
            except Exception as e:
                print(f"An error occurred during data generation: {e}")
            
        self.__save_data(
            file_type="json", 
            file_path=self.__get_report_data_file_name(
                file_type="json", 
                output_directory=output_directrory
                ), 
            data=json_data_list
        )
        
        self.__save_data(
            file_type="csv", 
            file_path=self.__get_report_data_file_name(
                file_type="csv", 
                output_directory=output_directrory
            ), 
            data=csv_file_data
        )
        
        end_time = time.time()

        elapsed_time = int(end_time - start_time)
        print(f"Duration: {str(datetime.timedelta(seconds=elapsed_time))}")
        
    def generate_metadata(self, file_type: str = "json", file_path: str = None):
        try:
            json_metadata_string=self.agent(message=generate_metadata(file_type=file_type))
            if file_type == "json":
                json_metadata_string = json.loads(json_metadata_string)
            
            file = self.__get_metadata_file_name() if not file_path else file_path
                                    
            self.__save_data(file_type, file_path=file, data=json_metadata_string)
            
        except Exception as e:
            print(f"An error occurred during metadata generation: {e}")
        
    def __generate_batches(self, num_of_reports, batch_size):
        window_sizes = []
        for i in range(num_of_reports // batch_size):
            window_sizes.append(batch_size)   
        if num_of_reports - sum(window_sizes) > 0:
            window_sizes.append(num_of_reports - sum(window_sizes))
        return window_sizes

    def __save_data(self, file_type, file_path: str, data):
        self.file_manager.write_data_to_file(file_type=file_type, file_path=file_path, data=data)

    def __convert_json_to_csv(self, response, include_header=True):
        translate = self.agent(message=convert_json_to_csv(data=response, include_header=include_header))
            
        return translate
    
    def __get_report_data_file_name(
            self, 
            file_type: str, 
            file_name = "reports_data", 
            output_directory: str = "data/raw"
        ): 
        file_name = f"{output_directory}/{file_name}.{file_type}"
        return file_name
    
    def __get_metadata_file_name(self, file_type: str = "json", file_name = "reports_metadata"):
        return f"data/raw/{file_name}.{file_type}"