from pydantic import BaseModel

class Address(BaseModel):
    city:str
    state:str 
    pin:int
    

class Paitent(BaseModel):
    name:str
    age:int
    gender:str 
    address:Address
    # address:
    # the address will be complecated to get city name or pincode or any information out of it so we create something called as nested_models

address_dict = {'city':'delhi','state':'delhi new','pin':230984}
address1 = Address(**address_dict)
paitent_dict = {'name':'prabhanshu','age':23,'gender':'male','address':address1}
patient1 = Paitent(**paitent_dict)

print(address1)
print(patient1)
print(patient1.address.city)

# better organization
# reusable
# readability
# validation