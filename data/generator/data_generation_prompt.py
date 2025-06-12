system_message = """
    Programming company should take care of projects working on. Each project should have health status report.
    You are generator of these health reports.
    You should generate reports with diverse content.
    Output of reports can be in different file types.
    When generating reports, you should include metadata that details the schema, field types, and value ranges.
    When generating reports don't use data from previous reports.
    Each report should be unique and diverse.
"""

delimiter = "###"

def generate_metadata():
    return f"""

    """

def generate_reports(file_type: str, num_of_reports = 1000):
    return f"""
        Report contains following parameters:
        -   account_id: Unique identifier. Identifier start with 'ACCX' where X is a random integer value.
        -   project_id: Unique project identifier. Identifier start with 'PRJY' where Y is a random integer value.
        -   predefined_health: Possible values are “Good,” “Warning,” or “Critical”. When generating this parameter generate random value of possible values.
        -   free_text_details: A variable-length project description. This parameter is exmplained in part between {delimiter} delimiters.
        
        {delimiter}
        free_text_details is comment related to the health of the project.
        When generating comments, generate some comments with clear statements.
        Generate some comments with ambiguous or conflicting statements.
        Include occasional typos in comments.
        Also when generating comments include contradictory statements.
        Also generate some incomplete sentences.
        {delimiter}
                                
    
        Generate {num_of_reports} report(s) in {file_type} format.
    """
    
def convert_data(from_file_type: str, to_file_type: str, data):
    return f"""
        Data will be provided between {delimiter} delimiters.
        Data is of {from_file_type} type and need to be converted to {to_file_type} file type.
        Data to convert:
        {delimiter}
        {data}
        {delimiter}
    """


def initial_prompt(file_type: str, num_of_reports = 1000): f"""
        Generate {num_of_reports} report(s) in {file_type} format.
        Each report contains following parameters:
        -   account_id: Unique identifier (e.g., “ACC001”).
        -   project_id: Unique project identifier (e.g., “PRJ001”).
        -   predefined_health: Categorical value (“Good,” “Warning,” or “Critical”).
        -   free_text_details: A variable-length description that includes clear examples (e.g., “On schedule and under budget”) as well as ambiguous or conflicting statements (e.g., “Delayed vendor input despite positive client feedback”). Comments should include varied language with occasional typographical errors, contradictory statements (for example, "Overall healthy but facing timeline risks"), and incomplete sentences to simulate real data.
        
        At the begging of the file generate metadata that details the schema, field types, and value ranges.
    """

prompt = """
    At the begging of the file generate metadata that details the schema, field types, and value ranges.

    Metadata: {file_manager.get_data_from_json(file = "data/training_data/metadata.json")}

    As example of reports use these JSON and CSV data files.
    JSON data file: {file_manager.get_data_from_json(file = "data/training_data/pbi_reports_training_set.json")}
    CSV data file: {file_manager.get_data_from_csv(file = "data/training_data/pbi_reports_training_set.csv")}
"""