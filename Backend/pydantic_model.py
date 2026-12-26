import json

from pydantic import BaseModel, Field, EmailStr, computed_field , field_validator

class Student(BaseModel):
    id: int = Field(..., description="The unique identifier of the student")
    name: str = Field(..., min_length=2, max_length=100, description="The name of the student")
    age: int = Field(..., ge=0, le=150, description="The age of the student")
    course: str = Field(..., description="The course of the student")
    email: EmailStr = Field(..., description="The email of the student")
    marks: int = Field(..., ge=0, le=100, description="The grade of the student")
    phone: str = Field(None, pattern=r'^\+?\d{10,15}$', description="The phone number of the student")

    @field_validator('name')
    @classmethod
    def check_name(cls, v):
        if not v.replace(" ", "").isalpha():
            raise ValueError("Name must contain only alphabetic characters and spaces")
        return v.title()

    @computed_field
    @property
    def is_passed(self) -> bool:
        return self.marks >= 40

"""

s1 = Student(id=1, name="John Doe", age=20, course="Computer Science", email="john.doe@example.com", marks=85, phone="+1234567890")
# print(s1.model_dump())

with open('dumy.json', 'r') as file:
    data = json.load(file)
data.append(s1.model_dump())
with open('dumy.json', 'w') as file:
    json.dump(data, file, indent=4)

"""

class StudentUpdate(BaseModel):
    name: str = Field(None, min_length=2, max_length=100, description="The name of the student")
    age: int = Field(None, ge=0, le=150, description="The age of the student")
    course: str = Field(None, description="The course of the student")
    email: EmailStr = Field(None, description="The email of the student")
    marks: int = Field(None, ge=0, le=100, description="The grade of the student")
    phone: str = Field(None, pattern=r'^\+?\d{10,15}$', description="The phone number of the student")

    @field_validator('name')
    @classmethod
    def check_name(cls, v):
        if v is not None and not v.replace(" ", "").isalpha():
            raise ValueError("Name must contain only alphabetic characters and spaces")
        return v.title() if v is not None else v