import json

from ..agent.agent import Agent
from utils.file_manager import FileManager

health_status_analyzer_system_message = """
    You are an expert in analyzing project health status reports. 
    Your task is to evaluate the health of a project based on free-text descriptions of its status indicators. 
    You will receive a free-text description and must return a JSON object with the following structure:

    {
        "summary": "<concise summary of key indicators>",
        "recommended_health": "<Good|Warning|Critical>",
        "confidence": <confidence score between 0 and 100>
    }

    Ensure that your response is valid JSON and does not contain any additional text or explanations.
"""

health_status_analyzer_prompt = """
    Analyze the following project health details based on the provided free-text description.

    Text: {free_text_details}
"""

class HealthStatusAnalyzer:
    
    def __init__(self):
        self.file_manager = FileManager()
        self.agent = Agent(system=health_status_analyzer_system_message)

    def analyze(self, data_file_path: str):
        if "json" in data_file_path:
            data = self.file_manager.get_data_from_json(data_file_path)
        elif "csv" in data_file_path:
            data = self.file_manager.get_data_from_csv(data_file_path)
        else:
            raise ValueError("Unsupported file type. Please provide a JSON or CSV file.")
        
        for record in data:
            free_text_details = record.get("free_text_details", "")
            if not free_text_details:
                continue
            
            response = self._analyze_health_status(free_text_details)
            
            if "recommended_health" in response and "predefined_health" in record:
                recommended_health = response["recommended_health"]
                predefined_health = record.get("predefined_health")
                if recommended_health != predefined_health:
                    print(f"Recommended health missmatch:\n {record}: \n {response} \n\n")

    def _analyze_health_status(self, free_text_details: str):
        if not free_text_details.strip():
            return {"error": "No details provided for analysis."}
        
        response = self.agent(message=health_status_analyzer_prompt.format(free_text_details=free_text_details))
        return self._parse_response(response)

    def _parse_response(self, response):
        try:
            data = json.loads(response)
            return data
        except Exception as e:
            # Handle invalid JSON or errors
            return {"error": str(e), "raw_response": response}