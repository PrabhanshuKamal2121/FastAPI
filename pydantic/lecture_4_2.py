#pydantic advanced/usefull == annotated

from pydantic import BaseModel,Field,EmailStr,AnyUrl
from typing import List,Dict,Optional,Annotated

class Patient(BaseModel):
    # field is used to add conditions to our variables/input
    name:str = Field(max_length=50)

    # annotated extra data bhejne ke kaam aata hai

    email:Annotated[EmailStr,Field(max_length=90,title='email of the student',description='give the email of the paitent in less that 90 chars',examples=['nitish@gmail.com','prabhanshukamal2121@gmail.com'])]
    linkedin_url:AnyUrl
    age:int = Field(gt=0,lt=120)
    weight:Annotated[float,Field(gt=0,strict=True)]
    married:Annotated[bool,Field(default=None,description='Is the patient married or not')]
    allergies:Annotated[Optional[List[str]],Field(default=None,max_length=5)]
    contact_details:Dict[str,str]


def update_patient_data(paitent:Patient):
    print(paitent.name)
    print(paitent.age)
    print(paitent.email)
    print(paitent.linkedin_url)
    print(paitent.weight)
    print(paitent.married)
    print(paitent.allergies)
    print(paitent.contact_details)
    print('updated')


def insert_patient_data(paitent:Patient):
    print(paitent.name)
    print(paitent.age)
    print(paitent.email)
    print(paitent.linkedin_url)
    print(paitent.weight)
    print(paitent.married)
    print(paitent.allergies)
    print(paitent.contact_details)
    print('inserted')


# patient_info = {'name':'prabhanshu','email':'prabhanshukamal2121@gmail.com','linkedin_url':'http://linkedin.com/1234','age':43,'weight':'75.2','contact_details':{'phone':'09128309128'}}
# abhi upar toh weight ko mai as a string bhi bhej rha hun but i will get in trouble sometime 
patient_info = {'name':'prabhanshu','email':'prabhanshukamal2121@gmail.com','linkedin_url':'http://linkedin.com/1234','age':43,'weight':75.2,'contact_details':{'phone':'09128309128'}}
# for that so we use in FIELD -->strict=True, so it will only accept float in weight

patient1=Patient(**patient_info)
insert_patient_data(patient1)
