import csv
import json

class FileManager:
    def get_data_from_json(self, file_path: str):
        output = []
        with open(file_path, "r") as json_file:
            data = json.load(json_file)
            output = data
        return output
    
    def get_data_from_csv(self, file_path: str):
        output = []
        with open(file_path, "r") as csv_file:
            reader = csv.reader(csv_file)
            header = next(reader)  # Read the header
            for row in reader:
                output.append(row)
        return output
    
    def write_json_lines(self, file_path: str, data: str):
        with open(file_path, "w") as f:
            json_data = json.loads(data)
            f.write("[\n")
            
            for idx, item in enumerate(json_data):
                for attributes in item:
                    f.write(json.dumps(attributes))
                if not idx == len(json_data) - 1:
                    f.write(",")
                f.write("\n")
                
            f.write("]")

    def write_data_to_file(self, file_type: str, file_path: str, data):
        if not data:
            return
        
        if file_type == "json":
            with open(file_path, "w") as f:
                json.dump(data, f, indent=2)
        elif file_type == "csv":
            with open(file_path, "w", newline='') as f:
               f.write(data)
