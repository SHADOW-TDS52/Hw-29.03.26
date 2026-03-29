class Work:
    def __init__(self, name):
        self.__name = name
    
    @property
    def name(self):
        return self.__name
    
    def work(self):
        print(f"{self.__name} is working")

class Stud:
    def __init__(self, name):
        self.name = name
    
    @property
    def name(self):
        return self.__name
    
    def study(self):
        print(f"{self.name} is studing")

class WorkSt(Work, Stud):
    def Hi(self):
        print(f"{self.name} says: Прив")


p = WorkSt("Shigaraki")
p.work()
p.study()
p.Hi()