from pydantic import BaseModel, Field
class MeasureCreate(BaseModel): student_id:str; incident_id:str|None=None; description:str=Field(min_length=5,max_length=1000); date:str; status:str='Pendente'
class MeasureUpdate(BaseModel): status:str
