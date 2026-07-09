from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List

app = FastAPI(
    title="Property Rental Management System"
)

# Data Model

class Property(BaseModel):
    id: int
    property_name: str
    location: str
    rent: float
    owner_name: str
    status: str

# Temporary Database

properties = []

# Create Property

@app.post("/properties")
def add_property(property: Property):
    for p in properties:
        if p["id"] == property.id:
            raise HTTPException(
                status_code=400,
                detail="Property ID already exists"
            )
    properties.append(property.dict())
    return {
        "message": "Property Added Successfully"
    }

# Read All Properties

@app.get("/properties")
def get_properties():
    return properties

# Read One Property

@app.get("/properties/{property_id}")
def get_property(property_id: int):
    for p in properties:
        if p["id"] == property_id:
            return p
    raise HTTPException(
        status_code=404,
        detail="Property Not Found"
    )

# Update Property

@app.put("/properties/{property_id}")
def update_property(
    property_id: int,
    updated_property: Property
):
    for index, p in enumerate(properties):
        if p["id"] == property_id:
            properties[index] = updated_property.dict()
            return {
                "message": "Property Updated Successfully"
            }
    raise HTTPException(
        status_code=404,
        detail="Property Not Found"
    )

# Delete Property

@app.delete("/properties/{property_id}")
def delete_property(property_id: int):
    for index, p in enumerate(properties):
        if p["id"] == property_id:
            properties.pop(index)
            return {
                "message": "Property Deleted Successfully"
            }
    raise HTTPException(
        status_code=404,
        detail="Property Not Found"
    )