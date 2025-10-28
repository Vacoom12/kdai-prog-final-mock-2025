class Engine:
    def __init__(self, engine_type: str, horsepower: int):
        self.engine_type = engine_type
        self.horsepower = horsepower
        self.running = False

    def start(self):
        if self.running:
            print("Engine is already running!")
        else:
            self.running = True
            print("Engine started.")

    def stop(self):
        if not self.running:
            print("Engine is already stopped!")
        else:
            self.running = False
            print("Engine stopped.")

    def __str__(self) -> str:
        return f"Engine type: {self.engine_type}, Horsepower: {self.horsepower}"