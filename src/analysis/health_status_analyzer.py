import json

from ..agent.agent import Agent
from utils.file_manager import FileManager

health_status_analyzer_system_message = """
    You are an expert in analyzing project health status reports.
    Report contains following parameters:
    -   account_id: Account identifier
    -   project_id: Unique project identifier
    -   predefined_health: Possible values are “Good,” “Warning,” or “Critical”.
    -   free_text_details: A variable-length project heath status description. 
    
    Your task is to evaluate the health of a project based on free_text_details parameter value.
    You will analyze the free_text_details parameter and return a summary of key indicators, recommended health status, and confidence score.

    You will receive a list of project health status reports in JSON or CSV format.
    Each report structure is described above.

    Your response should be in JSON format with the following structure.
    {{
        "report": {{
            "account_id": "<account_id>",
            "project_id": "<project_id>",
            "predefined_health": "<Good|Warning|Critical>",
            "free_text_details": "<free_text_details>"
        }},
        "analysis": {{
            "summary": "<concise summary of key indicators>",
            "recommended_health": "<Good|Warning|Critical>",
            "confidence": <confidence score between 0 and 100>
        }}
    }}
    Response should contain only report and analysis fields for each report where predefined_health is not equal to recommended_health.

    Ensure that your response is valid JSON and does not contain any additional text or explanations.
"""

health_status_analyzer_prompt = """
    Analyze the following list of project health details based on the system message.

    Text: {list_of_reports}
"""

class HealthStatusAnalyzer:
    
    def __init__(self):
        self.file_manager = FileManager()
        self.agent = Agent(system=health_status_analyzer_system_message)

    def analyze(self, data_file_path: str, batch_size: int = 10):
        if "json" in data_file_path:
            data = self.file_manager.get_data_from_json(data_file_path)
        elif "csv" in data_file_path:
            data = self.file_manager.get_data_from_csv(data_file_path)
        else:
            raise ValueError("Unsupported file type. Please provide a JSON or CSV file.")
        
        for record_index in range(0, len(data), batch_size):            
            response = self._analyze_health_status(data[record_index:record_index + batch_size])
            
            print(f"Analyzing records {record_index} to {record_index + batch_size - 1}...\n")
            print(f"Response: {response}\n")

    def _analyze_health_status(self, list_of_reports: list):    
        response = self.agent(message=health_status_analyzer_prompt.format(list_of_reports=list_of_reports))
        return self._parse_response(response)

    def _parse_response(self, response):
        try:
            data = json.loads(response)
            return data
        except Exception as e:
            # Handle invalid JSON or errors
            return {"error": str(e), "raw_response": response}