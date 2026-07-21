from dataclasses import dataclass , field

@dataclass
class Classroom():
    name : str
    members : list = field(default_factory = list)
    
    def add_member(self ,person ):
        if person.classroom is not None:
            person.classroom.members.remove(person)
        self.members.append(person)
        person.classroom =self
        
    
