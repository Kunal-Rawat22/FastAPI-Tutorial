from pydantic import BaseModel

class blog(BaseModel):
    title:str
    body:str

class BlogResponseDTO(blog):
    class Config:
        from_attributes = True

class UserRequestCO(BaseModel):
    name: str
    email: str
    password: str

class UserResponseDTO(BaseModel):
    name: str
    email: str
    class Config:
        from_attributes = True