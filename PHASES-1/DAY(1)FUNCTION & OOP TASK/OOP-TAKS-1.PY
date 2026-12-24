from abc import ABC , abstractmethod
class AIengeneer(ABC): #Abstraction
    @abstractmethod
    def __init__(self,name,stipend):
        self.name=name
        self.__stipend=stipend #Encapsulation
    def work(self):
        return f"{self.name} is learning Aiengeneer"
    def check_stipend(self):
        return f"Stipend : {self.__stipend}"
class LLMdeveloper(AIengeneer): #INHERITANCE
    def __init__(self, name, stipend,favorite_model):
        super().__init__(name, stipend)
        self.favorite_model = favorite_model
    def work(self): #Polymorphisam
        return f"{self.name} is  buling  apps by using {self.favorite_model}"
p = LLMdeveloper("AYAZ",18000,"CLAUD-FABLE_5.2")


print(p.work())
print(p.check_stipend())