class father:
    name = "rahul"
    age = 30
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display_info(self):
        print("Father's Name: {self.name}, Age: {self.age}")