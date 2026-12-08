
from pydantic import BaseModel, Field


# Step 1: Define a Student model
class Student(BaseModel):

    # Student name must be a string
    name: str

    # Age must be a positive integer
    age: int = Field(gt=0)

    # CGPA must be between 0 and 10
    cgpa: float = Field(ge=0, le=10)


# Step 2: Create student data
student = Student(
    name="Rahul",
    age=22,
    cgpa=8.5
)


# Step 3: Display the object
print(student)


# Step 4: Access individual fields
print("\nStudent Name:", student.name)
print("Age:", student.age)
print("CGPA:", student.cgpa)


# Step 5: Convert into dictionary
print("\nDictionary:")
print(student.model_dump())


# Step 6: Convert into JSON
print("\nJSON:")
print(student.model_dump_json(indent=4))
