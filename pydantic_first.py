from pydantic import BaseModel,Field
from typing import List,Dict

class Patient(BaseModel):
  name : str
  age : int
  weight: float= Field(gt=0)
  diseases: List[str]
  contact: Dict[str,str]


patient_info = {'name':'Amir', 'age': 22,'weight':55.3,
                'diseases':['flu','fever','cough'],'contact':{'phone':'12345','email':'abc@gmail.com'}} ;
patient1 = Patient(**patient_info)

def patients_data (patient:Patient):

    print(patient.name)
    print(patient.age)
    print(patient.contact)
    print(patient.diseases)
    print('inserted')


def patients_updatedata (patient:Patient):

    print(patient.name)
    print(patient.age)
    print('updated')

patients_data(patient1)
patients_updatedata(patient1)