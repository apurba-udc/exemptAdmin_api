from pydantic import BaseModel
from typing import Optional
from datetime import datetime
import base64

class ExemptListBase(BaseModel):
    REG_NUMBER: str
    OWNER_NAME: Optional[str] = None
    OWNER_GROUP: Optional[str] = None
    REFERENCE: Optional[str] = None
    CONTACT_NUMBER: Optional[str] = None
    APPROVED_BY: Optional[str] = None
    COMMENTS: Optional[str] = None
    SUSPENDED: Optional[bool] = None
    DATE_CREATED: Optional[datetime] = None

class ExemptListCreate(ExemptListBase):
    PIC: Optional[str] = None  # Base64 encoded image

class ExemptListUpdate(BaseModel):
    OWNER_NAME: Optional[str] = None
    OWNER_GROUP: Optional[str] = None
    REFERENCE: Optional[str] = None
    CONTACT_NUMBER: Optional[str] = None
    APPROVED_BY: Optional[str] = None
    COMMENTS: Optional[str] = None
    PIC: Optional[str] = None  # Base64 encoded image
    SUSPENDED: Optional[bool] = None
    DATE_CREATED: Optional[datetime] = None

class ExemptListResponse(ExemptListBase):
    ID: int
    PIC: Optional[str] = None  # Base64 encoded image
    
    class Config:
        from_attributes = True
        
    @classmethod
    def from_orm_with_pic(cls, db_obj):
        # Convert binary PIC to base64 string
        pic_base64 = None
        if db_obj.PIC:
            pic_base64 = base64.b64encode(db_obj.PIC).decode('utf-8')
            
        return cls(
            ID=db_obj.ID,
            REG_NUMBER=db_obj.REG_NUMBER,
            OWNER_NAME=db_obj.OWNER_NAME,
            OWNER_GROUP=db_obj.OWNER_GROUP,
            REFERENCE=db_obj.REFERENCE,
            CONTACT_NUMBER=db_obj.CONTACT_NUMBER,
            APPROVED_BY=db_obj.APPROVED_BY,
            COMMENTS=db_obj.COMMENTS,
            PIC=pic_base64,
            SUSPENDED=db_obj.SUSPENDED,
            DATE_CREATED=db_obj.DATE_CREATED
        )

# Authentication schemas
class UserLogin(BaseModel):
    username: str
    password: str

class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    username: Optional[str] = None
