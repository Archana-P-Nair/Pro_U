from pydantic import BaseModel, EmailStr
from typing import Optional, List
from datetime import datetime

# User Schemas
class UserCreate(BaseModel):
    email: EmailStr
    username: str
    password: str

class UserLogin(BaseModel):
    username: str
    password: str

class UserResponse(BaseModel):
    id: int
    email: str
    username: str
    created_at: datetime
    
    class Config:
        from_attributes = True

class Token(BaseModel):
    access_token: str
    token_type: str

# Project Schemas
class ProjectCreate(BaseModel):
    title: str
    document_type: str  # 'docx' or 'pptx'
    topic: str
    structure: Optional[dict] = None

class ProjectUpdate(BaseModel):
    title: Optional[str] = None
    structure: Optional[dict] = None

class SectionResponse(BaseModel):
    id: int
    title: str
    content: Optional[str]
    order: int
    
    class Config:
        from_attributes = True

class ProjectResponse(BaseModel):
    id: int
    title: str
    document_type: str
    topic: str
    structure: Optional[dict]
    created_at: datetime
    updated_at: datetime
    sections: List[SectionResponse] = []
    
    class Config:
        from_attributes = True

# Section Schemas
class SectionCreate(BaseModel):
    title: str
    order: int

class ContentGenerate(BaseModel):
    section_id: int

class ContentRefine(BaseModel):
    section_id: int
    prompt: str

# Feedback Schemas
class FeedbackCreate(BaseModel):
    section_id: int
    feedback_type: str  # 'like', 'dislike', 'comment'
    comment: Optional[str] = None