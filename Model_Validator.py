from pydantic import BaseModel,Field,field_validator,EmailStr,model_validator
from typing import List,Dict

class Patient(BaseModel):
  name : str
  age : int
  email:EmailStr
  diseases: List[str]
  contact : Dict[str,str]

  @model_validator(mode='after')
  def validate_emergencycontact(self):
     if self.age>60 and 'emergency' not in self.contact:
        raise ValueError("Patient older than 60 must have emergency contact number")
     return self
   
  





patient_info = {'name':'Amir', 'age': 22, 'contact':{'phone':'34567','emergency':'56789'}
               , 'diseases':['flu','fever','cough'],'email':'abc@NBP.com'} ;
patient1 = Patient(**patient_info)

def patients_data (patient:Patient):

    print(patient.name)
    print(patient.age)
    print(patient.email)

patients_data(patient1)