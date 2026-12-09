from setuptools import find_packages,setup 
from typing import List 


def get_requiremnents()->List[str]: 
    '''
    this is the fucnction will return of requiremets 

    ''' 
    requirement_list:List[str]=[]
    try: 
        with open('requirement.txt','r') as file: 
            #read lines 
            lines=file.readlines() 
            for line in lines: 
                requirement=line.strip() 
                if requirement and requirement!='-e .':
                    requirement_list.append(requirement)
    except: 
        print("requirement.txt file not found")
    return requirement_list


setup( 
    name="Networksecurirty" ,
    version="0.0.1",
    author="hemaraju bora", 
    packages=find_packages(), 
    install_requires=get_requiremnents()
)