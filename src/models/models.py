from typing import Dict, Any, Optional
from pydantic import BaseModel, Field, validator, field_validator
import re

class CacheHeaders(BaseModel):
    Accept: Optional[str] = None
    Accept_Encoding: Optional[str] = None
    Host: Optional[str] = None
    User_Agent: Optional[str] = None
    X_Amzn_Trace_Id: Optional[str] = None

class CacheResponse(BaseModel):
    args: Optional[Dict[str, Any]] = None
    headers: Optional[CacheHeaders] = None
    origin: Optional[str] = None
    url: Optional[str] = None

class UserAgentHeader(BaseModel):
    user_agent: str = Field(..., alias='user-agent')

    @field_validator('user_agent')
    def validate_user_agent(cls, v):
        if not v.startswith('python-requests/'):
            raise ValueError('Invalid user agent format')
        return v


class OriginData(BaseModel):
    origin: str

    @field_validator('origin')
    def validate_ip_address(cls, v):
        ip_pattern = r'^(\d{1,3}\.){3}\d{1,3}$'
        if not re.match(ip_pattern, v):
            raise ValueError('Invalid IP address format')
        return v