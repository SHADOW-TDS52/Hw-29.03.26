class Person:
    def __init__(self, name, age):
        self.__name = name
        self.__age = age

    @property
    def age(self):
        return self.__age
    
    @age.setter
    def get_age(self, age):
        if 0 < age < 110:
            self.age = age
        else:
            print("Некорректный возраст")

    @property
    def age(self):
        return self.__name
    
    def p_p(self):
        print(f"Name: {self.__name}\tAge: {self.__age}")

    p = Person("Den", 27)
    p.p_p()
    p.get_age = 67
    print(p.age)
    p.get_age = 25
    p.p_p
        

    