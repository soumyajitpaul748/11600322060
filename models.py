from pydantic import BaseModel, HttpUrl, constr
from typing import Optional

class URLRequest(BaseModel):
    long_url: HttpUrl
    validity_minutes: Optional[int] = 30
    custom_code: Optional[constr(pattern=r'^[a-zA-Z0-9_-]{4,10}$')] = None  # type: ignore # for Pydantic v2

class URLResponse(BaseModel):
    short_url: str
    expiry: str
