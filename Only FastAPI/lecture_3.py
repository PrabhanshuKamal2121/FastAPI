from fastapi import FastAPI,HTTPException,Path,Query
import json


app = FastAPI()

def load_data():
    with open('paitent.json','r') as f:
        data = json.load(f)

    return data

@app.get('/')
def main():
    return {'message':'Welcome to MediFlow'}

@app.get('/about')
def about_hospital():
    return {'message':'A fully fuctional API to management system'}

@app.get('/view')
def view():
    data = load_data()
    return data

@app.get('/paitient/{patient_id}')
def patient_view(patient_id:str=Path(..., description= 'ID of the patient in the DB',example='P001')):
    data = load_data()
    # yeh niche data meh key dhundega and phir uske badh uske badh match karega agar value dhundhega toh data[patient_id]
    if patient_id in data:
        return data[patient_id]
    # return ke badh kuch run nahi hota hai BASICS
    raise HTTPException(status_code=400,detail="this patient don't exist")

# query parameter down from lecture
@app.get('/sort')
def sort_patients(sort_by:str = Query(...,description='sort on the basis of height weight or bmi'),order:str = Query('asc',description='order by asc and desc')):
    valid_field=['height','weight','bmi']

    if sort_by not in valid_field:
        raise HTTPException(status_code=400,detail=f'Invalid field select from {valid_field}')
    
    if order not in ['asc','desc']:
        raise HTTPException(status_code=400,detail='Invalid field, input from asc and desc')
    order_by=True if order == 'desc' else False
    data = load_data()
    sorted_data=sorted(data.values(),key=lambda x:x.get(sort_by,0),reverse=order_by)

    return sorted_data