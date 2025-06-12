from predefined_health import PredefinedHealth

class PBIReport:
    account_id: str
    project_id: str
    predefined_health: PredefinedHealth
    free_text_details: str

    def __init__(self, account_id, project_id, predefined_health, free_text_details):
        self.account_id = account_id
        self.project_id = project_id
        self.predefined_health = predefined_health
        self.free_text_details = free_text_details