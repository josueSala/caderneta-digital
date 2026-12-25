from pydantic import BaseModel, Field
class StudentCreate(BaseModel): code:str=Field(min_length=2,max_length=20); name:str=Field(min_length=3,max_length=120); class_id:str; grade:str=Field(min_length=1,max_length=20); status:str='Activo'
