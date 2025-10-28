class Fighter:
    def __init__(self, model: str, speed: int, manufacturer: str):
        self.model = model
        self.speed = speed
        self.manufacturer = manufacturer

    def description(self):
        print(f"{self.manufacturer}: {self.model}")
    
    def mach(self) -> float:
        return self.speed * 0.00081
    
    def updateSpeed(self, newSpeed: int):
        self.speed = newSpeed
