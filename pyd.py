from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Validate_class(BaseModel):
    name: str
    age: int
    email: str
    salary: float
    emp_years: int
@app.post("/validate")
def validate_data(data: Validate_class):
    approved = (
        data.salary > 500000 and
        data.emp_years >= 2 and
        data.age >= 18 and
        "@" in data.email
        )
    return {
        "name": data.name,
        "age": data.age,
        "email": data.email,
        "salary": data.salary,
        "emp_years": data.emp_years,
        "approved": "approved" if approved else "rejected"
        }