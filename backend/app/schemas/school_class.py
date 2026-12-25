from pydantic import BaseModel, Field
class ClassCreate(BaseModel): name:str=Field(min_length=2,max_length=40); grade:str=Field(min_length=1,max_length=20); shift:str=Field(min_length=2,max_length=20)
