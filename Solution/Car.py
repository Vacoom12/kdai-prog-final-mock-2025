from Engine import Engine

class Car:
    def __init__(self, brand: str, model: str, engine: Engine):
        self.brand = brand
        self.model = model
        self.engine = engine

    def startCar(self):
        self.engine.start()

    def stopCar(self):
        self.engine.stop()

    def carInfo(self):
        print(f"{self.brand} {self.model} with {self.engine}")