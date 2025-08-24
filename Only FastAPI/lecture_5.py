# post and put

from fastapi import FastAPI,HTTPException,Query,Path
from fastapi.responses import JSONResponse
from pydantic import BaseModel,computed_field,field_validator,Field
import json
from typing import Annotated,Literal,Optional

app=FastAPI()

def load_data():
    with open('paitent.json','r') as f:
        data = json.load(f)
    
    return data

def save_data(data):
    with open('paitent.json','w') as f:
        json.dump(data,f)

# class Address(BaseModel):
#     city:str 
#     state:str 
#     pin :int




class Patient(BaseModel):
    # "name": "Ananya Verma", "city": "Guwahati", "age": 28, "gender": "female", "height": 1.65, "weight": 90.0, "bmi": 33.06, "verdict": "Obese"
    id:Annotated[str,Field(...,description='ID of the patient',examples=['P001'])]
    name:Annotated[str,Field(...,description='Name of the patient')]
    # city:Address
    city:Annotated[str,Field(...,description='City where the patient is living')]
    age:Annotated[int,Field(...,gt=0,lt=120,description='Age of the patient')]

    # we are using literal for particular input values

    gender:Annotated[Literal['male','female'],Field(...,description='Enter your gender from male and female')]
    height:Annotated[float,Field(...,gt=0,description='enter your height in meters')]
    weight:Annotated[float,Field(...,gt=0,description='enter your weight in KGs')]


    @computed_field
    @property
    def bmi(self)->float:
        bmi = round((self.weight/(self.height**2)),2)
        return bmi
    
    @computed_field
    @property
    def verdict(self)->str:
        if self.bmi <18.5:
            return 'Underweight'
        elif self.bmi<24.9:
            return 'Healthy weight'
        elif self.bmi<30:
            return 'Overweight'
        else:
            return 'Obese'
        

class Patient_update(BaseModel):
    name:Annotated[Optional[str],Field(default=None,description='Enter the name to be updated',examples=['Nitish'])]
    city:Annotated[Optional[str],Field(default=None,description='Enter the city to be updated',examples=['delhi'])]
    age:Annotated[Optional[int],Field(default=None,description='Enter the name to updated',examples=[34])]
    gender:Annotated[Optional[Literal['male','female']],Field(default=None,description='Enter the gender you want to update',examples=['female'])]
    height:Annotated[Optional[float],Field(default=None,description='Enter the height you wanted to',examples=[3.5])]
    weight:Annotated[Optional[float],Field(default=None,description='Enter your desired height',examples=[50])]






@app.get('/')
def hello():
    return {'message':'This is a test'}

@app.post('/create')
def create_paitent(patient:Patient):
    data = load_data()
    if patient.id in data:
        raise HTTPException(status_code=400,detail='Paitent already exist')
    
    data[patient.id]=patient.model_dump(exclude=['id'])

    save_data(data)

    return JSONResponse(status_code=200,content={'message':'patient created successfully'})

@app.put('/edit/{patient_id}')
def update_patient(patient_id:str,updatePatient:Patient_update):
    data = load_data()
    if patient_id not in data:
        raise HTTPException(status_code=400,detail='Invalid Patient ID')
    
    existing_patient_info =data[patient_id]
    #exclude_unset=True because when we give certain values other values tend to come as none and it will also get uptdated in data



    # updatePatient this is not a dictionairy
    updated_patient_info = updatePatient.model_dump(exclude_unset=True)
    # changed the patient info in dictionairy
    for key,value in updated_patient_info.items():
        existing_patient_info[key]=value 
    
    # ab bmi aur verdict ko calculate karne ke liye ham yeh data meh id add karenge aur patient wala main class model meh bhej denge
    existing_patient_info['id']=patient_id
    patient_pydantic_obj = Patient(**existing_patient_info)

    existing_patient_info=patient_pydantic_obj.model_dump(exclude='id')
    data[patient_id]=existing_patient_info

    save_data(data)
    return JSONResponse(status_code=200,content={'message':'Patient successfully updated'})



@app.delete('/delete/{paitent_id}')
def delete_patient(paitent_id):
    data = load_data()
    if paitent_id not in data:
        raise HTTPException(status_code=400,detail='Patient does not exist')
    # use del to deleta data
    del data[paitent_id]

    save_data(data)
    return JSONResponse(status_code=200,content={'message':'Successfully deleted'})