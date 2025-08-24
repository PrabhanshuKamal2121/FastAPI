# serialization
from pydantic import BaseModel

class Address(BaseModel):
    city:str
    state:str 
    pin:int
    

class Paitent(BaseModel):
    name:str
    age:int
    gender:str = 'Male' # default value
    address:Address
    # address:
    # the address will be complecated to get city name or pincode or any information out of it so we create something called as nested_models

address_dict = {'city':'delhi','state':'delhi new','pin':230984}
address1 = Address(**address_dict)
paitent_dict = {'name':'prabhanshu','age':23,'gender':'male','address':address1}
patient1 = Paitent(**paitent_dict)

# print(address1)
# print(patient1)
# print(patient1.address.city)

# better organization
# reusable
# readability
# validation

# temp=patient1.model_dump()
# method to extact a dictionairy
# temp=patient1.model_dump_json()
# now as json

# also when exporting we can use something as include or exclude to get a particular data or remove a particular data from the data that has to be exported meaning selected data will get exported
# temp=patient1.model_dump_json(include=['name','gender'])
# temp=patient1.model_dump_json(exclude={'address':['state']})
# we also have exclude_unset meaning agar gender by default hamlog male set kiya hai and kisi neh koi input nahi diya toh woh wala value output nahi hoga
temp=patient1.model_dump_json(exclude_unset=True)

print(temp)
print(type(temp))