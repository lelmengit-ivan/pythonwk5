from pythwk5 import Smartphone, GamingSmartphone
# ...existing code...
class Animal:
    """Base class for all animals"""
    
    def __init__(self, name, habitat):
        self.name = name
        self.habitat = habitat
    
    def move(self):
        raise NotImplementedError("Subclasses must implement move() method")
    
    def speak(self):
        raise NotImplementedError("Subclasses must implement speak() method")
    
    def get_info(self):
        return f"{self.name} lives in {self.habitat}"


class Bird(Animal):
    def __init__(self, name, habitat, wingspan_cm):
        super().__init__(name, habitat)
        self.wingspan_cm = wingspan_cm
    
    def move(self):
        return f"🦅 {self.name} is flying through the sky! ✈️"
    
    def speak(self):
        return f"🐦 {self.name} says: Tweet tweet! 🎵"
    
    def build_nest(self):
        return f"🏠 {self.name} is building a nest in the trees!"


class Fish(Animal):
    def __init__(self, name, habitat, fin_count):
        super().__init__(name, habitat)
        self.fin_count = fin_count
    
    def move(self):
        return f"🐠 {self.name} is swimming in the water! 🌊"
    
    def speak(self):
        return f"🐟 {self.name} says: Glub glub! 💦"
    
    def blow_bubbles(self):
        return f"🫧 {self.name} is blowing bubbles! 💭"


class Mammal(Animal):
    def __init__(self, name, habitat, leg_count):
        super().__init__(name, habitat)
        self.leg_count = leg_count
    
    def move(self):
        return f"🐾 {self.name} is running on {self.leg_count} legs! 🏃"
    
    def speak(self):
        return f"🐕 {self.name} says: Roar/Growl/Bark! 🗣️"
    
    def give_birth(self):
        return f"👶 {self.name} is giving birth to live young!"


class Snake(Animal):
    def __init__(self, name, habitat, length_cm):
        super().__init__(name, habitat)
        self.length_cm = length_cm
    
    def move(self):
        return f"🐍 {self.name} is slithering on the ground! 🛝"
    
    def speak(self):
        return f"🐍 {self.name} says: Hiss hiss! 🎶"
    
    def shed_skin(self):
        return f"✨ {self.name} is shedding its skin!"


# Demonstration function
def demonstrate_polymorphism():
    """Demonstrate polymorphism with different animals"""
    
    animals = [
        Bird("Eagle", "Mountains", 200),
        Fish("Clownfish", "Coral Reef", 7),
        Mammal("Lion", "Savannah", 4),
        Snake("Python", "Jungle", 300)
    ]
    
    print("🎪 ANIMAL POLYMORPHISM DEMONSTRATION 🎪")
    print("=" * 50)
    
    for animal in animals:
        print(f"\n{animal.get_info()}")
        print(animal.move())
        print(animal.speak())
        
        # Demonstrate unique methods
        if isinstance(animal, Bird):
            print(animal.build_nest())
        elif isinstance(animal, Fish):
            print(animal.blow_bubbles())
        elif isinstance(animal, Mammal):
            print(animal.give_birth())
        elif isinstance(animal, Snake):
            print(animal.shed_skin())


# Main execution
if __name__ == "__main__":
    print("ASSIGNMENT 1: SMARTPHONE CLASS DEMONSTRATION")
    print("=" * 50)
    
    # Create regular smartphone
    my_phone = Smartphone("Samsung", "Galaxy S23", 256, 8, 50)
    my_phone.power_on()
    my_phone.install_app("Instagram")
    my_phone.install_app("WhatsApp")
    print(my_phone.get_specs())
    print(my_phone.take_photo())
    
    # Create gaming smartphone
    gaming_phone = GamingSmartphone("ASUS", "ROG Phone", 512, 16, 64, "Adreno 730", 165)
    gaming_phone.power_on()
    gaming_phone.install_app("PUBG Mobile")
    gaming_phone.install_app("Call of Duty Mobile")
    gaming_phone.enable_gaming_mode()
    print(gaming_phone.get_specs())
    print(gaming_phone.play_game("PUBG Mobile"))
    
    print("\n" + "=" * 50)
    print("ASSIGNMENT 2: POLYMORPHISM CHALLENGE")
    print("=" * 50)
    
    demonstrate_polymorphism()