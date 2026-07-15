# Pydantic
# 1. Define a Pydantic model that represents the ideal schema of the data.
# This includes the expected fields, their types, and any validation constraints (e.g., gt=0 for positive numbers).

# 2. Instantiate the model with raw input (usually a dictionary or JSON-like structure).
# Pydantic will automatically validate the data and coerce it into the correct Python types (if possible).
# If the data doesn't meet the model's requirements, Pydantic raises a ValidationError.

# 3. Pass the validated model object to functions or use it throughout your codebase.
# This ensures that every part of your program works with clean, type-safe, and logically valid data.

from pydantic import BaseModel, EmailStr, AnyUrl, Field
from typing import List, Dict, Optional, Annotated

class Patient(BaseModel):

    name: Annotated[str, Field(max_length=50, title='Name of the patient', description='Give the name of the patient in less than 50 chars', examples=['Nitish', 'Amit'])]
    email: EmailStr
    linkedin_url: AnyUrl
    age: int = Field(gt=0, lt=120)
    weight: Annotated[float, Field(gt=0, strict=True)]
    married: Annotated[bool, Field(default=None, description='Is the patient married or not')]
    allergies: Annotated[Optional[List[str]], Field(default=None, max_length=5)]
    contact_details: Dict[str, str]


def update_patient_data(patient: Patient):

    print(patient.name)
    print(patient.age)
    print(patient.allergies)
    print(patient.married)
    print('updated')

patient_info = {'name':'nitish', 'email':'abc@gmail.com', 'linkedin_url':'http://linkedin.com/1322', 'age': '30', 'weight': 75.2,'contact_details':{'phone':'2353462'}}

patient1 = Patient(**patient_info)

update_patient_data(patient1)