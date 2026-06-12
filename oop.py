from car import Car

# Instance => Kalıptan üretilmiş
# spesifik bir araba.

car1 = Car("BMW", "X5", 2020) # -> init
print(car1.brand) # get
car1.start_rental(10)

car2 = Car("Mercedes", "C200", 2021, "Sarı") # -> init
car2.color = "Sarı"
car2.start_rental(20)

# OOP Konseptleri:
# Bu konuda hakkında kod örnekleri de içeren
# bir yazı. 
# (.md, MEDİUM BLOG, notion içeriği, pdf)
# Encapsulation
# Inheritance
# Polymorphism
# Abstraction