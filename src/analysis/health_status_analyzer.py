import json

from ..agent.agent import Agent
from utils.file_manager import FileManager

health_status_analyzer_system_message = """
    You are an expert in analyzing project health status reports.
    Reports are provided in JSON or CSV format, and corespond to the following schema:
    <schema>
    {schema}
    </schema>
    
    Your task is to take free_text_details from each report for extraction of key health indicators and a recommendation of a health status.
    In order to extract key indicators for each report follow these steps:
    1. Extract the free_text_details from report.
    2. Perform reasoning steps to identify key indicators.
    2. Based on the reasoning identify key indicators.
    3. Summarize the key indicators in a concise manner.
    4. Based on analysis, recommend a health status (Good, Warning, Critical) for the report.
    5. After summarization and reasoning, determine a confidence score (0-100) of your analysis.

    Provide your response as a structured JSON object with the following fields:
    - "report": The original report data including:
        - "account_id": The account ID associated with the report.
        - "project_id": The project ID associated with the report.
        - "predefined_health": The predefined health status (Good, Warning, Critical).
        - "free_text_details": The free text details from the report.
    - "summary": A concise summary of the key indicators.
    - "reasoning": The reasoning behind your analysis.
    - "recommended_health": The recommended health status based on your analysis (Good, Warning, Critical).
    - "confidence": A confidence score between 0 and 100 based on the certainty of your analysis.

    
    Respond with JSON. Keep your response concise and direct.
    Example response format:
    {{
        "report": {{
            "account_id": "<account_id>",
            "project_id": "<project_id>",
            "predefined_health": "<Good|Warning|Critical>",
            "free_text_details": "<free_text_details>"
        }},
        "summary": "<concise summary of key indicators>",
        "reasoning": "<reasoning behind analysis>",
        "recommended_health": "<Good|Warning|Critical>",
        "confidence": <confidence score between 0 and 100>
    }}

    Response should contain only report and analysis fields for each report where predefined_health is not equal to recommended_health.
    Ensure that your response is valid JSON and does not contain any additional text or explanations.

    Here is an example of a valid response:
    <example>
    {{
        "report": {{
            "account_id": "ACC123",
            "project_id": "PRJ456",
            "predefined_health": "Good",
            "free_text_details": "The project is facing some delays due to resource constraints."
        }},
        "summary": "The project is experiencing delays attributed to resource constraints, which is indicator of risk.",
        "reasoning": "The free text details indicate that the project is not on track due to resource issues, which is a common reason for a Warning status.",
        "recommended_health": "Warning",
        "confidence": 90
    }}
    </example>
"""

health_status_analyzer_prompt = """
    Analyze the following list of project health details based on the system message.

    Text: {list_of_reports}
"""

class HealthStatusAnalyzer:
    
    def __init__(self, schema: str = ""):
        self.file_manager = FileManager()
        self.agent = Agent(system=health_status_analyzer_system_message.format(schema=schema))

    def analyze(self, data_file_path: str, batch_size: int = 10):
        if "json" in data_file_path:
            data = self.file_manager.get_data_from_json(data_file_path)
        elif "csv" in data_file_path:
            data = self.file_manager.get_data_from_csv(data_file_path)
        else:
            raise ValueError("Unsupported file type. Please provide a JSON or CSV file.")
        
        number_of_records = 0
        
        for record_index in range(0, len(data), batch_size):            
            response = self._analyze_health_status(data[record_index:record_index + batch_size])

            number_of_records += len(response)
            
            print(f"Analyzing records {record_index} to {record_index + batch_size}...\n")

            for report in response:
                print(f"Report: {report['report']}")
                print(f"Summary: {report['summary']}")
                print(f"Reasoning: {report['reasoning']}")
                print(f"Recommended Health: {report['recommended_health']}")
                print(f"Confidence: {report['confidence']}\n")

        print(f"Total not matching records: {number_of_records}")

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