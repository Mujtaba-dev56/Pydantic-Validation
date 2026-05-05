from pydantic import BaseModel,Field,field_validator,EmailStr
from typing import List,Dict


class Patient(BaseModel):
  name : str
  age : int
  email:EmailStr
  diseases: List[str]

  @field_validator('email' ,mode='before')
  @classmethod
  def email_validator(cls,value):
      valid_domains = ['HBL.com','NBP.com','UBL.com']
      domain_name=value.split('@')[-1]
      if domain_name not in valid_domains:
          raise ValueError('Not a valid domain')
      return value    


  @field_validator('name')
  @classmethod
  def capital_name(cls,value):
   
    return value.upper()


patient_info = {'name':'Amir', 'age': 22
               , 'diseases':['flu','fever','cough'],'email':'abc@NBP.com'} ;
patient1 = Patient(**patient_info)

def patients_data (patient:Patient):

    print(patient.name)
    print(patient.age)
    print(patient.email)
    print(patient.diseases)
    print('inserted')

patients_data(patient1)