from pydantic import BaseModel, ConfigDict, Field,EmailStr, computed_field, field_validator

class Student(BaseModel):
    id: int = Field(..., description="The unique identifier of the student")
    name: str = Field(..., description="The name of the student")
    age: int = Field(..., description="The age of the student")
    email: EmailStr = Field(..., description="The email address of the student")
    course: str = Field(..., description="The course the student is enrolled in")
    marks: int = Field(..., ge=0, le=100, description="The marks obtained by the student")

    @field_validator('name')
    @classmethod
    def name_must_not_be_empty(cls, v):
        if not v.replace(" ", "").isalpha():
            raise ValueError('Name cannot contain numbers or special characters')
        return v.title()

class StudentUpdate(BaseModel):
    name: str | None = Field(None, description="The name of the student")
    age: int | None = Field(None, description="The age of the student")
    email: EmailStr | None = Field(None, description="The email address of the student")
    course: str | None = Field(None, description="The course the student is enrolled in")
    marks: int | None = Field(None, ge=0, le=100, description="The marks obtained by the student")

    @field_validator('name')
    @classmethod
    def name_must_not_be_empty(cls, v):
        if not v.replace(" ", "").isalpha():
            raise ValueError('Name cannot contain numbers or special characters')
        return v.title()

class StudentResponse(Student):
    model_config = {"from_attributes": True}
    @computed_field
    @property
    def grade(self) -> str:
        if self.marks >= 90:
            return "A"
        elif self.marks >= 80:
            return "B"
        elif self.marks >= 70:
            return "C"
        elif self.marks >= 60:
            return "D"
        else:
            return "F"
        