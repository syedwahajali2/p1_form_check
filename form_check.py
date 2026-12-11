from pydantic import BaseModel, Field, ValidationError


class Appointment(BaseModel):
    patient_name: str
    age: int = Field(ge=1, le=120)
    treatment: str


forms = [
    {"patient_name": "Ali", "age": 25, "treatment": "scaling"},
    {"patient_name": "Sara", "age": "paanch", "treatment": "filling"},
    {"patient_name": "Bilal", "age": 30},
]

for form in forms:
    try:
        appointment = Appointment.model_validate(form)
        print("Theek:", appointment)
    except ValidationError as error:
        print("Reject:", form["patient_name"], "-", error.error_count(), "galti")
