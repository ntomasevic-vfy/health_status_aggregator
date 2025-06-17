import datetime
import json
import os
import time

from src.agent.agent import Agent
from utils.file_manager import FileManager
from data.generator.data_generation_prompt import generate_metadata, generate_reports, convert_json_to_csv, system_message, delimiter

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
                response = self.__generate_json_data(batch)
                json_data_list += json.loads(response)
                
                csv_data = self.__convert_json_to_csv(response, include_header=True if idx == 0 else False)
                csv_file_data += f"""{csv_data}\n"""
                
                print(f"Batch {idx + 1}/{len(batch_list)} completed.")
            except json.JSONDecodeError as e:
                print(f"JSON decoding error: {e}")
                print(f"Error in response data or converting data, skipping this batch. \n Response:\n{response}\nConverted CSV:\n{csv_data}")
            except Exception as e:
                print(f"An error occurred during data generation: {e}")
            
        self.__save_data(file_type="json", file_path=self.__get_report_data_file_name(file_type="json", output_directory=output_directrory), data=json_data_list)
        self.__save_data(file_type="csv", file_path=self.__get_report_data_file_name(file_type="csv", output_directory=output_directrory), data=csv_file_data)
        
        end_time = time.time()

        elapsed_time = int(end_time - start_time)
        print(f"Duration: {str(datetime.timedelta(seconds=elapsed_time))}")
        
    def generate_metadata(self, file_path: str = None):
        try:
            json_metadata_string=self.agent(message=generate_metadata("json"))
            json_metadata=json.loads(json_metadata_string)
            
            file = self.__get_metadata_file_name() if not file_path else file_path
                                    
            self.__save_data("json", file_path=file, data=json_metadata)
            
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

    def __generate_json_data(self, size):
        response = self.agent(message=generate_reports.format(num_of_reports=size, delimiter=delimiter))
        
        return response
    
    def __get_report_data_file_name(self, file_type: str, file_name = "reports_data", output_directory: str = None):
        if output_directory:
            os.makedirs(f"{output_directory}/{file_type}", exist_ok=True)
            return f"{output_directory}/{file_type}/{file_name}.{file_type}"
        else:
            os.makedirs(f"data/raw/{file_type}", exist_ok=True)
            return f"data/raw/{file_type}/{file_name}.{file_type}"
    
    def __get_metadata_file_name(self, file_type: str = "json", file_name = "reports_metadata"):
        os.makedirs("data/metadata", exist_ok=True)
        return f"data/metadata/{file_name}.{file_type}"