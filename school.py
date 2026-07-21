from dataclasses import dataclass , field


@dataclass
class School():
    name : str 
    classrooms : list = field(default_factory = list)
    students : list = field(default_factory = list)
    teachers : list = field(default_factory = list)
    
  
