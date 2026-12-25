from pydantic import BaseModel, Field
class IncidentCreate(BaseModel): date:str; time:str; description:str=Field(min_length=10,max_length=2000); location:str=Field(min_length=2,max_length=100); student_ids:list[str]=Field(min_length=1); witnesses:str=''; other_people:str=''
