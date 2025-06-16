delimiter = "###"

system_message = """
    Programming company should take care of its projects. Because of that each project should have health status report.
    You are generator of these project health reports.
    
    Report contains following parameters:
        -   account_id: Unique identifier (e.g., “ACC001”).
        -   project_id: Unique project identifier (e.g., “PRJ001”). Multiple projects can be attached to the same account.
        -   predefined_health: Possible values are “Good,” “Warning,” or “Critical”.
        -   free_text_details: A variable-length project description. 
    
    Each generated report must be unique and must not duplicate or reuse any previously generated data, values, or examples.
"""

def generate_reports(num_of_reports = 100):
    return f"""
        Generate {num_of_reports} project health reports.
        Provide them in JSON format.
        
        Make sure that:
        - account_id can be the same for multiple reports in format "ACCXXXXX" where XXXXX is integer.
        - project_id is a unique identifier in format "PRJXXXXX" where XXXXX is integer. Each project_id must be unique and must not duplicate or reuse any previously generated data, values, or examples.
        - predefined_health has predefined values: "Good", "Warning", or "Critical". When generating reports, make sure that the distribution of these values is balanced but not in any order.
        - free_text_details is a variable-length project description. This parameter is exmplained in part between {delimiter} delimiters.
        
        {delimiter}
            free_text_details is comment related to the health of the project.
            When generating comments, generate some comments with clear statements.
            Generate some comments with ambiguous or conflicting statements.
            Include occasional typos in comments.
            Also when generating comments include contradictory statements.
            Also generate some incomplete sentences.
        {delimiter}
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