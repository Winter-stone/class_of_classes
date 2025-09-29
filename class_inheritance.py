from simple_car_class import Car_info

class Car_details(Car_info):
    def __init__(self, brand, model, make, engine_type, capacity, power):
        self.model = model
        self.make = make
        self.engine = self.Engine(engine_type, capacity, power)
        super().__init__(brand)

    def __repr__(self):
        return "Car Class that shows Car brand | Car Model | Car Make & Engine details"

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

    def show_details(self):
        return {
            'Brand': self.brand,
            'Model': self.model,
            'Make': self.make,
            'Engine Type': self.engine.engine_type,
            'Capacity': self.engine.capacity,
            'Power':self.engine.power
        }

my_car = Car_details('Volkswagen', 'Golf 5', '2007', 'R32', '3.2L', 'V6')
my_car


my_car.engine.show_engine_type()


[my_car.show_details()]