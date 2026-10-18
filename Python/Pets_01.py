class Dog:
    def __init__(self, name, age, weight):
        self.name = name
        self.age = age
        self.weight = weight
class Cat:
    def __init__(self, name, age, weight):
        self.name = name
        self.age = age
        self.weight = weight
cat_dog = input("Do you have a cat or dog? ").lower()
if cat_dog == "dog":
  name = input("what is your dog's name? ")
  age = int(input("how old is your dog in years? "))
  weight = float(input("How much does you dog weigh in kilograms? "))
  dog01 = Dog(name, age, weight)
  print(dog01.age)
#   if dog01.age <= 2
#     dog01 = dog01_child
#   elif dog01.age <=5:
#     dog01 
else:
  name = input("what is your cat's name? ")
  age = int(input("how old is your cat in years? "))
  weight = float(input("How much does you cat weigh in kilograms? "))
  cat01 = Cat(name, age, weight)
  print(cat01.age)
  