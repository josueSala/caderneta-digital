from dataclasses import dataclass
@dataclass
class Incident: id:str; date:str; time:str; description:str; location:str; student_ids:list; witnesses:str; other_people:str
