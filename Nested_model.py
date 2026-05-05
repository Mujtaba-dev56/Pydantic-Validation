from pydantic import BaseModel


class Address (BaseModel):
    city:str
    state:str
    pincode: int

class Patient(BaseModel):
    name: str
    age :int
    gender:str
    address: Address

address_dict={'city':'Lahore','state':'Punjab','pincode':'12345'}

address1=Address(**address_dict)

patient_dict={'name':'Ali','age':20,'gender':'male','address':address1}

patient1= Patient(**patient_dict)

print(patient1)
print(patient1.age)
print(patient1.address.state)