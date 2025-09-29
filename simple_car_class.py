class Car_info:
    def __init__(self, brand, model, make):
        self.model = model
        self.make = make
        self.brand = brand

    def __repr__(self):
        return "Car Class that shows Car brand | Car Model & Make"

    def show_model(self):
        print(f'Car Model: {self.model}')

    def show_make(self):
        print(f"Car Make: {self.make}")
        
    def show_brand(self):
        print(f"Car Brand: {self.brand}")

    def show_details(self):
        return {
            'Brand': self.brand,
            'Model': self.model,
            'Make': self.make
        }

my_car = Car_info('Volkswagen', 'Golf V', '2007')
my_car


my_car.show_brand()


my_car.show_model()



my_car.show_details()