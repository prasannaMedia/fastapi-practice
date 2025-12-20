from pydantic import BaseModel

class UserBase(BaseModel):
    name:str
    email:str
    
    
class UserCreate(UserBase):
    pass




class LoginRequest(BaseModel):
    email:str
    password:str
    