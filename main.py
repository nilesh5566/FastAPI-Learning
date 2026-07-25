from fastapi import FastAPI, HTTPException
import json
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field, computed_field
from typing import Annotated, Literal, Optional



app = FastAPI()

class Patient(BaseModel):

    patient_id: Annotated[int, Field(..., description="Unique identifier for the patient", example=1)]
    name: Annotated[str, Field(..., description="Full name of the patient", example="John Doe")]
    city: Annotated[str, Field(..., description="City of residence", example="New York")]
    age: Annotated[int, Field(..., description="Age of the patient", example=30)]
    gender: Annotated[Literal["Male", "Female", "Others"], Field(..., description="Gender of the patient", example="Male")]
    height: Annotated[float, Field(..., gt=0, description="Height of the patient in meters", example=1.75)]
    weight: Annotated[float, Field(..., gt=0, description="Weight of the patient in kilograms", example=70.5)]


    @computed_field
    @property
    def bmi(self) -> float:
        return round(self.weight / (self.height ** 2), 2)

    @computed_field
    @property
    def verdict(self) -> str:
        if self.bmi < 18.5:
            return "Underweight"
        elif 18.5 <= self.bmi < 24.9:
            return "Normal weight"
        elif 25 <= self.bmi < 29.9:
            return "Overweight"
        else:
            return "Obesity"

        
class PatientUpdate(BaseModel):
    name: Optional[str] = Field(default=None, description="Full name of the patient", example="John Doe")
    city: Optional[str] = Field(default=None, description="City of residence", example="New York")
    age: Optional[int] = Field(default=None, description="Age of the patient", example=30)
    gender: Optional[Literal["Male", "Female", "Others"]] = Field(default=None, description="Gender of the patient", example="Male")
    height: Optional[float] = Field(default=None, gt=0, description="Height of the patient in meters", example=1.75)
    weight: Optional[float] = Field(default=None, gt=0, description="Weight of the patient in kilograms", example=70.5)


def load_data():
    with open("patients.json", "r") as file:
        data = json.load(file)
    return data


def save_data(data):
    with open("patients.json", "w") as file:
        json.dump(data, file, indent=4)



@app.get("/")
def home():
    return {"message": "Patient Management System API is running."}

@app.get("/about")
def about():
    return {"message": "A fully functional Patient Management System API built with FastAPI."}


@app.get("/views")
def get_views():
    data = load_data()
    return data

@app.get("/patient/{patient_id}")
def get_patient(patient_id: int):
    data = load_data()
    for patient in data:
        if patient["patient_id"] == patient_id:
            return patient
    raise HTTPException(status_code=404, detail="Patient not found")

@app.get("/sort")
def sort_patients(sort_by: str = None, order: str = "asc"):
    valid_sort_by = ["height", "weight", "age", "bmi"]
    if sort_by not in valid_sort_by:
        raise HTTPException(
            status_code=400,
            detail="Invalid or missing sort_by parameter. Use one of: height, weight, age, bmi."
        )
    if order not in ["asc", "desc"]:
        raise HTTPException(
            status_code=400,
            detail="Invalid order parameter. Use 'asc' or 'desc'."
        )

    data = load_data()
    reverse_order = order == "desc"
    return sorted(data, key=lambda x: x[sort_by], reverse=reverse_order)
    
@app.post("/create")
def create_patient(patient: Patient):
    data = load_data()

    # Check duplicate patient ID
    for existing_patient in data:
        if existing_patient["patient_id"] == patient.patient_id:
            raise HTTPException(
                status_code=400,
                detail="Patient ID already exists."
            )

    # Add new patient
    data.append(patient.model_dump())

    # Save data
    save_data(data)

    return JSONResponse(
        status_code=201,
        content={"message": "Patient created successfully."}
    )



@app.put("/edit/{patient_id}")
def update_patient(patient_id: int, patient: PatientUpdate):
    data = load_data()

    if not any(existing_patient["patient_id"] == patient_id for existing_patient in data):
        raise HTTPException(status_code=404, detail="Patient not found")

    update_data = patient.model_dump(exclude_unset=True)
    if not update_data:
        raise HTTPException(status_code=400, detail="No update fields provided.")

    index = [existing_patient["patient_id"] for existing_patient in data].index(patient_id)
    for key, value in update_data.items():
        data[index][key] = value

    save_data(data)
    return JSONResponse(
        status_code=200,
        content={"message": "Patient updated successfully."}
    )




@app.delete("/delete/{patient_id}")
def delete_patient(patient_id: int):
    data = load_data()

    if not any(existing_patient["patient_id"] == patient_id for existing_patient in data):
        raise HTTPException(status_code=404, detail="Patient not found")

    data = [existing_patient for existing_patient in data if existing_patient["patient_id"] != patient_id]

    save_data(data)
    return JSONResponse(
        status_code=200,
        content={"message": "Patient deleted successfully."}
    )