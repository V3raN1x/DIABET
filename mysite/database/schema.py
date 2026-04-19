from pydantic import BaseModel

class DiabeteSchema(BaseModel):
    Pregnancies: int
    Glucose:int
    BloodPressure: int
    SkinThickness: int
    Insulin:float
    BMI:float
    DiabetesPedigreeFunction:float
    Age:int
