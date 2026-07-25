
from pydantic import BaseModel, EmailStr, ValidationError, Field, field_validator
from typing import List, Dict, Any


class Patient(BaseModel):
    name: str = Field(
        ..., min_length=1, max_length=100, title="Name",
        description="Name must be a non-empty string with a maximum length of 100 characters"
    )
    age: int = Field(
        ..., gt=0, lt=150, title="Age",
        description="Age must be a positive integer between 0 and 150"
    )
    email: EmailStr = Field(
        ..., title="Email",
        description="Email must be a valid email address"
    )
    weight: float = Field(
        ..., gt=0, title="Weight",
        description="Weight must be a positive number"
    )
    married: bool
    allergies: List[str] = Field(
        ..., title="Allergies",
        description="Allergies must be a list of strings"
    )
    contacts: Dict[str, Any] = Field(
        ..., title="Contacts",
        description="Contacts must be a dictionary with string keys and any type of values"
    )

    @field_validator("allergies")
    @classmethod
    def validate_allergies(cls, v):
        if not isinstance(v, list):
            raise ValueError("Allergies must be a list of strings")
        for allergy in v:
            if not isinstance(allergy, str):
                raise ValueError("Each allergy must be a string")
        return v

    @field_validator("contacts")
    @classmethod
    def validate_contacts(cls, v):
        if not isinstance(v, dict):
            raise ValueError("Contacts must be a dictionary with string keys and any type of values")
        for key in v.keys():
            if not isinstance(key, str):
                raise ValueError("Each contact key must be a string")
        return v
    
    

def insert_patient_data(patient: Patient):
    print(patient.name)
    print(patient.age)
    print(patient.weight)
    print(patient.email)
    print(patient.married)
    print(patient.allergies)
    print(patient.contacts)

    print(f"Patient {patient.name} with age {patient.age}, email {patient.email}, weight {patient.weight}, married {patient.married}, allergies {patient.allergies}, and contacts {patient.contacts} has been successfully added to the system.")


if __name__ == "__main__":
    patient_info = {"name": "John Doe", "age": 30, "email": "john.doe@example.com", "weight": 70.5, "married": True, "allergies": ["pollen", "dust"], "contacts": {"email": "john.doe@example.com"}}

    try:
        patient = Patient(**patient_info)
        insert_patient_data(patient)
    except ValidationError as exc:
        print("Validation failed:\n", exc)
