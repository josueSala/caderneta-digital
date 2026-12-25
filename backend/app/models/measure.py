from dataclasses import dataclass
@dataclass
class Measure: id:str; student_id:str; incident_id:str|None; description:str; date:str; status:str
