import uuid
from datetime import date, datetime, timedelta
from pydantic import BaseModel, confloat, conint, field_validator, Field 
from typing import Union, Optional, Literal
from enums import DepartmentEnum

class Module(BaseModel):
    id: Union[int, uuid.UUID]
    name: str
    professor: str
    credits: Literal[10, 20] # Only 10 or 20 credits allowed
    registration_code: str

class Student(BaseModel):
    id: uuid.UUID
    name: str
    date_of_birth: date = Field(default_factory=lambda: datetime.today().date()) # Default to today's date.. default_factory used to avoid mutable default argument issue
    GPA: float = Field(default=0.0, ge=0.0, le=4.0) # GPA between 0.0 and 4.0
    course: Union[str, None] = None
    department: DepartmentEnum
    fees_paid: bool
    modules: list[Module] = Field(default=[], max_items=10) # max_items = 10 .. list contains at most 10 items


    @field_validator('date_of_birth')
    @classmethod
    def ensure_16_or_over(cls, value: date) -> date:
        sixteen_years_ago = datetime.now() - timedelta(days=16*365)
        if value > sixteen_years_ago.date():
            raise ValueError('Student must be at least 16 years old')
        return value
    
    @field_validator('modules')
    @classmethod
    def validate_module_length(cls, value):
        if len(value) and len(value) != 3:
            raise ValueError('List of modules should have length 3')
        return value