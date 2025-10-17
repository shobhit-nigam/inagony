from pydantic import BaseModel , ConfigDict
from typing import Optional 
import json

class User(BaseModel):
    model_config = ConfigDict(exclude_none=True)
    name : str
    nickname : str | None = None 

u = User(name = "batman") 
ser_u = u.model_dump_json(exclude_none=True)
print(ser_u)  
