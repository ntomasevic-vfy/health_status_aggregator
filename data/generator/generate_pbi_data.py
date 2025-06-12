import os
import time

from src.agent.agent import Agent
from utils.file_manager import FileManager
from data.generator.data_generation_prompt import generate_reports, convert_data, system_message

class GeneratePBIData:
    agent = Agent(system=system_message)
    file_manager = FileManager()
        
    def __call__(self, file_type_list: list, num_of_reports = 1000, batch_size = 10):
        print("Data generation started...")
        
        window_sizes = self.__generate_batches(num_of_reports, batch_size)
        
        start_time = time.time()
        
        for idx, batch in enumerate(window_sizes):
            
            response = self.__generate_data(file_type_list[0], batch)
            self.__save_data(file_type_list[0], response, file_index=idx)
            
            for file_type in file_type_list[1:]:
                translate = self.__translate_data(file_type_list, response, file_type)
                self.__save_data(file_type, translate, file_index=idx)
                
            print(f"Batch {idx + 1}/{len(window_sizes)} completed.")
        
        end_time = time.time()

        elapsed_time = end_time - start_time
        print(f"Duration: {elapsed_time:.2f} seconds")
        

    def __generate_batches(self, num_of_reports, batch_size):
        window_sizes = []
        for i in range(num_of_reports // batch_size):
            window_sizes.append(batch_size)   
        if num_of_reports - sum(window_sizes) > 0:
            window_sizes.append(num_of_reports - sum(window_sizes))
        return window_sizes

    def __save_data(self, file_type, data, file_index=0):
        self.file_manager.write_data_to_file(self.__get_file_name(file_type, file_index), data)

    def __translate_data(self, file_type_list, response, file_type):
        translate = self.agent(
                    message=convert_data(
                        from_file_type=file_type_list[0],
                        to_file_type=file_type,
                        data=response,
                        )
                    )
            
        return translate

    def __generate_data(self, file_type, size):
        response = self.agent(
                    message=generate_reports(
                        file_type=file_type, 
                        num_of_reports=size,
                        )
                    )
        
        return response
    
    def __get_file_name(self, file_type: str, file_index: int):
        os.makedirs(f"data/raw/{file_type}", exist_ok=True)
        if (file_index == 0):
            return f"data/raw/{file_type}/reports_data.{file_type}"
        else:
            return f"data/raw/{file_type}/reports_data_{file_index}.{file_type}"