from pydantic import BaseModel , ConfigDict
from typing import Optional 
import json

class User(BaseModel):
    model_config = ConfigDict(exclude_none=True)
    name : str
    nickname : Optional[str] # <-- no default, implicitly optional 

u = User(name = "batman") 
print(u.dict())  

print()