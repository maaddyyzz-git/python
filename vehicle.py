class Vehicle:
    def __init__(self,model,year):
        self.__model = model
        self.__year = year
    def get_model(self):
        return self.__model
    def get_year(self):
        return self.__year
    def display_info(self):
        print(self.__model)
        print(self.__year)
class Car(Vehicle):
    def __init__(self,model,year,price):
        super().__init__(model,year)
        self.__price = price
        self.price_after_discount = 0
    def discount(self):
        dis = (self.__price / 100) * 10
        self.price_after_discount = self.__price - dis
    def display_info(self):
        print("Model :\t",self.get_model())
        print("Year :\t",self.get_year())
        print("Original Price :\t",self.__price)
        print("Price after discount :\t", self.price_after_discount)
class Motorcycle(Vehicle):
    def __init__(self,model,year,price,launch_year):
        super().__init__(model,year)
        self.__price = price
        self.__launch = launch_year
        self.price_after_discount = 0
    def discount(self):
        dis = (self.__price / 100) * 25
        self.price_after_discount = self.__price - dis
    def display_info(self):
        print("Model :\t",self.get_model())
        print("Year :\t",self.get_year())
        print("Original price :\t",self.__price)
        print("Price after discount :\t", self.price_after_discount)
        print("Launched Year :\t",self.__launch)
Toyota = Car("Toyota Urban Cruiser Hyryder",2020,2150000)
Toyota.display_info()
Toyota.discount()
Toyota.display_info()

Bajaj = Motorcycle("CT 100",2016,30000,2017)
Bajaj.display_info()
Bajaj.discount()
Bajaj.display_info()