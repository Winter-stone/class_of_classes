import pandas as pd
from simple_car_class import Car_info

class Car_details(Car_info):
    def __init__(self, brand, model, make, engine_type, capacity, power):
        self.model = model
        self.make = make
        self.engine = self.Engine(engine_type, capacity, power)
        self.car_sheet = []
        self.get_cars()
        super().__init__(brand)

    def get_cars(self):
        while True:
            cars = input('Car Brand, Model, Make, Engine_type, Capacity & Power: ').split(",")

            if 'quit' in cars:
                break

            if len(cars) != 6:
                print('Only Six Parameters Required (Car Brand, Model, Make, Engine_type, Capacity & Power)')
                continue

            elif len(cars) == 6:
                self.brand = cars[0]
                self.model = cars[1]
                self.make = cars[2]
                self.engine.engine_type = cars[3]
                self.engine.capacity = cars[4]
                self.engine.power = cars[5]
                
                self.car_sheet.append({
                    'Brand': self.brand,
                    'Model': self.model,
                    'Make': self.make,
                    'Engine Type': self.engine.engine_type,
                    'Capacity': self.engine.capacity,
                    'Power':self.engine.power
                })

            if len(self.car_sheet) >= 5:
                break       

    def __repr__(self):
        return "Car Class that Manufactures a list of Card"

    def show_model(self):
        print(f'Car Model: {self.model}')

    def show_make(self):
        print(f"Car Make: {self.make}")

    class Engine:
        def __init__(self, engine_type, capacity, power):
            self.engine_type = engine_type
            self.capacity = capacity
            self.power = power

        def show_engine_type(self):
            print(f'Car Engine Type: {self.engine_type}')

        def show_capacity(self):
            print(f"Car Capacity: {self.capacity}")

        def show_power(self):
            print(f"Car Power: {self.power}")

    def get_details(self):
        car_df = pd.DataFrame(self.car_sheet)
        self.car_overview = car_df
        return self.car_overview

my_car = Car_details('Volkswagen', 'Golf 5', '2007', 'R32', '3.2L', 'V6')
my_car

my_car.get_details()

