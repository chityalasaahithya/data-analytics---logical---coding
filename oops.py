class student:
    name="rahul"
    age=20
    def __init___(self,name,age):
        print("hello from the constructor")
       
        self.name = name
        self.age = age
    def display(self):
        print("name:",self.name)
        print("age:",self.age)    