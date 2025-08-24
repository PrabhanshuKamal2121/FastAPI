# pydantic

from pydantic import BaseModel,EmailStr,AnyUrl
from typing import List,Dict,Optional

class Patient(BaseModel):
    name:str
    age:int
    email:EmailStr
    Linkedin:AnyUrl
    # can add more features like weight:float but agar input(patient1) meh woh nahi bhejte hai new wali chiz toh error aayega
    weight:float
    married:bool =False#setting default value
    allergy:List[str]
    #list ke andhar ka chiz validate kar rahe hai same in niche dict
    contact_details:Optional[Dict[str,str]]=None#iska matlab optional
    # by default sab required hai but upar ek example hai how to make things optional

def insert_paitent_data(patient:Patient):
    print(patient.name)
    print(patient.age)
    print('inserted')
# can now create multiple fucntions without code mess
def update_paitent_data(patient:Patient):
    print(patient.name)
    print(patient.age)
    print('inserted')

# patient_info={'name':'nitish', 'age':30,'weight':34.5,'married':True,'allergy':['almond','nothing'],'contact_details':{'email':'abc@gmail.com','phone':'2908734'}} after adding email niche se continue hait


#agar yha par '30' bhi bhejte hai toh woh khud se change kar 
# deta hai and int 30 bna deta hai

patient_info={'name':'nitish', 'age':30,'weight':34.5,'married':True,'allergy':['almond','nothing'],'Linkedin':'http://linkedin.com','email':'abc@gmail.com','contact_details':{'phone':'2908734'}}

patient1=Patient(**patient_info)
# ** == meaning unpacking dictionaries
insert_paitent_data(patient1)