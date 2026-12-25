from pydantic import BaseModel, Field
class LoginInput(BaseModel): username:str=Field(min_length=2,max_length=40); password:str=Field(min_length=1,max_length=100)
