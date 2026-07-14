


from typing import Optional

from pydantic import BaseModel


class AUTH_base(BaseModel):
    pass



class TokenData(AUTH_base):
    username: Optional[str] = None


class User(AUTH_base):
    id: str
    email: Optional[str] = None
    name: Optional[str] = None
    avatar: Optional[str] = None