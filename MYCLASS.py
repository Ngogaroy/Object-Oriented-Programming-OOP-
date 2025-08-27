# Parent class
class Smartphone:
    def __init__(self, brand, model, storage, battery):
        self.brand = brand
        self.model = model
        self.storage = storage  # in GB
        self.battery = battery  # in mAh

    def call(self, number):
        print(f"{self.brand} {self.model} is calling {number}... 📞")

    def charge(self, percent):
        print(f"{self.brand} {self.model} is charging to {percent}% 🔋")

    def specs(self):
        print(f"📱 {self.brand} {self.model} - {self.storage}GB, {self.battery}mAh")

# Child class (inheritance + polymorphism)
class GamingSmartphone(Smartphone):
    def __init__(self, brand, model, storage, battery, gpu):
        # Reuse parent constructor
        super().__init__(brand, model, storage, battery)
        self.gpu = gpu  # Extra attribute for gaming phones

    # Overriding method (Polymorphism)
    def specs(self):
        print(f"🎮 Gaming Phone: {self.brand} {self.model} - {self.storage}GB, "
              f"{self.battery}mAh, GPU: {self.gpu}")

    def play_game(self, game):
        print(f"{self.brand} {self.model} is playing {game} smoothly! 🕹️")

# Creating objects
phone1 = Smartphone("Samsung", "Galaxy S24", 256, 4500)
phone2 = GamingSmartphone("Asus", "ROG Phone 7", 512, 6000, "Adreno 740")

# Using methods
phone1.specs()
phone1.call("+254712345678")

phone2.specs()
phone2.play_game("Call of Duty Mobile")
