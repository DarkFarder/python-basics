class Car(object):
    def __init__(self,brand,model,color):
        self.brand=brand
        self.model=model
        self.color=color
    def run(self):
        print('i can run!')
class Gasoline(Car):
    def run(self):
        print('i can run with gasoline!')
class ElectricCar(Car):
    def __init__(self,brand, model,color,battery):
        super().__init__(brand,model,color)
        self.battery=battery
    def run(self):
        print(f'i can run with electric,i have {self.battery} kwh battery! ')
bmw=Gasoline("宝马","X5","蓝色")
print(bmw.brand)
print(bmw.model)
print(bmw.color)
bmw.run()
tesla=ElectricCar("特斯拉","model 3","白色","82")
print(tesla.brand)
print(tesla.model)
print(tesla.color)
tesla.run()
