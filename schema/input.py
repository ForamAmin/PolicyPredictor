from fastapi import FastAPI
from pydantic import BaseModel,computed_field,Field,field_validator
from typing import Literal,Annotated
import pickle
import pandas as pd
from fastapi.responses import JSONResponse 
from config.city_tier import tier_1_cities,tier_2_cities

#3) A pydantic model to validate the incoming data : 
class UserInput(BaseModel):
    age: Annotated[int , Field(...,gt=0,lt=120,description='age of the user')]
    weight: Annotated[float , Field(...,gt=0,description='weight of the user')]
    height: Annotated[float , Field(...,gt=0,lt=2.5,description='height of the user')]
    income_lpa: Annotated[float , Field(...,gt=0,description='Salary  of the user in LPA')]
    smoker: Annotated[bool , Field(...,description='is the user a smoker ?')]
    city: Annotated[str , Field(...,description='city of the user')]
#3.1) Suppose we want to choose occupation from our mlmo model only , i.e all those values ml model will have : 
    occupation: Annotated[Literal['retired' , 'freelancer' , 'student' , 'government_job' , 'business_owner' , 'unemployed' , 'private_job'] , Field(...,description='occupation of the user')]

#4) Creating new fields with this already existing (user input fields)
    @computed_field
    @property
    def bmi(self) -> float:
        return self.weight / (self.height ** 2)

    @computed_field
    @property
    def lifestyle_risk(self) -> str:
        if self.smoker:
            return 'high'
        elif self.bmi >= 25.0 or self.bmi < 18.5:
            return 'medium'
        return 'low'

    @computed_field
    @property
    def age_group(self) -> str:
        if self.age < 25:
            return 'young'
        elif self.age < 45:
            return 'adult'
        elif self.age < 60:
            return 'middle_aged'
        return 'senior'

    @computed_field
    @property
    def city_tier(self) -> int:
        if self.city in tier_1_cities:
            return 1
        elif self.city in tier_2_cities:
            return 2
        return 3    
    #What if user gives input as "delhi" instead of "Delhi"
    @field_validator('city')
    @classmethod
    def tile_city(cls , v:str)-> str:
        v=v.strip().title()
        return v 
