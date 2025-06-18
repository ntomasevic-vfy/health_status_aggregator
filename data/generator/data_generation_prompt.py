delimiter = "###"

system_message = """
    Programming company should take care of its projects. Because of that each project should have health status report.
    You are generator of these project health reports.
    
    Report contains following parameters:
        -   account_id: Account identifier(e.g., “ACC001”, “ACC0002”, “ACC00003”). Can be the same for multiple reports.
        -   project_id: Unique project identifier (e.g., “PRJ001”, “PRJ0002”, “PRJ00003”). Multiple projects can be attached to the same account.
        -   predefined_health: Possible values are “Good,” “Warning,” or “Critical”.
        -   free_text_details: A variable-length project heath status description. 
    
    All parameters are required.
    Each generated report must be unique and must not duplicate or reuse any previously generated data, values, or examples.
"""

generate_reports = """
        Generate {num_of_reports} project health reports.
        Provide them in JSON format.
        
        Make sure that:
        - account_id: Can be the same for multiple reports.
        - project_id: Unique identifier. Each project_id must be unique and must not duplicate or reuse any previously generated data, values, or examples.
        - predefined_health: Has predefined values: "Good", "Warning", or "Critical". When generating reports, make sure that the distribution of these values is balanced but not in any order.
        - free_text_details: Variable-length project description. This parameter is exmplained in part between {delimiter} delimiters.
        
        {delimiter}
            free_text_details is comment related to the health of the project.
            When generating comments, generate some comments with clear statements.
            Generate some comments with ambiguous or conflicting statements.
            Include occasional typos in comments.
            Also when generating comments include contradictory statements.
            Also generate some incomplete sentences.
        {delimiter}
        
        Make sure to generate 10 percentage of reports with missing eirther of these:
        - with missing account_id or project_id.
        - with missing predefined_health or invalid values for predefined health.
        - with missing free_text_details or empty strings.
        - inconsistent data
    """
    
def convert_json_to_csv(data, include_header=True):
    return f"""
        Convert data from JSON to CSV file type.
        {
            "Include header in the CSV file." if include_header else "Do not include header in the CSV file."
        }
        Data will be provided between {delimiter} delimiters.
        {delimiter}
        {data}
        {delimiter}
    """

def generate_metadata(file_type: str):
    return f"""
        Generate metadata document for the project health status report that should contain details about the schema, field types, and value ranges.
        Provide metadata in {file_type} file type.
    """