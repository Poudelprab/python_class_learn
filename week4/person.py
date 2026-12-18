class Person:
    def __init__(self, name, address, age):
        self.__name = name
        self.address = address
        self.age = age

    @property
    def name(self):
        return self.__name

    @name.setter
    def name(self, value):
        self.__name = value

    def greet(self):
        print("Hi, " + self.name)

person = Person("Alice", "Queen Street", 23)
person.greet()
person.name = "Christine"
person.greet()
