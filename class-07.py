class Animal():  # 父類別
    def __init__(self, name):
        self.name = name

    def fly(self):
        print(f"{self.name} fly!!")

class Bird(Animal):  # 子類別,繼承自父類別 Animal
    def myMethod(self):
        print("Hello World")

p = Bird("parrot")
p.fly()        # parrot fly!!
p.myMethod()   # Hello World