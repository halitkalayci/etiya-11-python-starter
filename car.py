# Spesifik bir araba değil, arabanın blueprint'i (kalıp)
class Car():
    # constructor - yapıcı method
    #initialize
    def __init__(self, brand, model, year, color="Belirtilmemiş"):
        self.brand = brand
        self.model = model
        self.year = year
        self.color = color
        print("Car classı oluşturuldu")
    
    # Classın içine erişmek için.
    # self parametresi => python tarafından
    # otomatik olarak sağlanır.
    def start_rental(self, days):
        print(days)
        print(self.brand + " Kiralama başladı renk: " + self.color)
    def stop_rental(self):
        print(self.brand + " Kiralama bitti")