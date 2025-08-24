# pydantic advanced/usefull == Field validators
# field validotor kuch particular data specific to your company set kar sakta hai like only email with hdfc will get a discount

## continue from pydantic 1:03:22

from pydantic import BaseModel,Field,AnyUrl,field_validator,EmailStr,model_validator,computed_field
from typing import List,Dict,Optional,Annotated

class Patient(BaseModel):
    name:str 
    email:EmailStr
    linkedin_url:AnyUrl
    age:int
    height:float
    weight:float
    married:Annotated[bool,Field(default=True)]
    allergies:Optional[List[str]]=None
    contact_details:Dict[str,str]

    @model_validator(mode='after')
    # ham yha par age greater than sixty peh contact meh ek emergency contact hona chahiye
    def validate_emergenct_contact(cls,model):
        if model.age>60 and 'emergency' not in model.contact_details:
            raise ValueError('Patients older than 60 must have an emergency contact')
        return model



    @field_validator('email')
    # yeh ek class method hota hai
    @classmethod
    def email_validator(cls,value):
        valid_domains=['hdfc.com','sbi.com','axisbank.com']
        domain_name=value.split('@')[-1]
        if domain_name not in valid_domains:
            raise ValueError('Not in valid domain')
        return value
    
    #this also for transformation like changing patient name to uppercase
    @field_validator('name')
    @classmethod
    def tranform_name(cls,value):
        return value.upper()
    
    # works in two modes before mode and after mode
    @field_validator('age',mode='before') # read below
    @classmethod
    def age_validate(cls,value):
        if 0<value<=120:
            return value
        else:
            raise ValueError('Change age,you should be a minor')
        
    # before ka matlab hai ki agar input age ka str hota hai toh pydantic automatic usse change kardeta hai jisse type cursion kehte hai but idhar hamne mode='before' kiya hai matlab yeh type cursion hone se pehle yha value bhej dega and phir ham log kuch perform karenge matlab error, 
    # so issko nahi karna chahiye


    @computed_field
    # hame jab kuch calculate karna ho toh iska use karke karte hai
    @property
    # property rakhna jaruri hai after computed field
    def calc_bmi(self)->float:
        bmi = round(self.weight/(self.height**2),2)
        return bmi




def update_patient_data(paitent:Patient):
    print(paitent.name)
    print(paitent.age)
    print(paitent.email)
    print(paitent.linkedin_url)
    print(paitent.weight)
    print(paitent.married)
    print(paitent.allergies)
    print(paitent.contact_details)
    print(paitent.calc_bmi)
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
    print(paitent.calc_bmi)
    print('inserted')


# patient_info = {'name':'prabhanshu','email':'prabhanshukamal2121@gmail.com','linkedin_url':'http://linkedin.com/1234','age':43,'weight':'75.2','contact_details':{'phone':'09128309128'}}

# abhi upar toh weight ko mai as a string bhi bhej rha hun but i will get in trouble sometime 


# patient_info = {'name':'prabhanshu','email':'prabhanshukamal2121@gmail.com','linkedin_url':'http://linkedin.com/1234','age':43,'weight':75.2,'contact_details':{'phone':'09128309128'}}

# for that so we use in FIELD -->strict=True, so it will only accept float in weight

patient_info = {'name':'prabhanshu','email':'prabhanshukamal2121@hdfc.com','linkedin_url':'http://linkedin.com/1234','age':67,'height':3.4,'weight':75.2,'contact_details':{'phone':'09128309128','emergency':'2093842234'}}

#by using field validator now i can only send particular data


patient1=Patient(**patient_info)
insert_patient_data(patient1)
