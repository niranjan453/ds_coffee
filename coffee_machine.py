

from abc import ABC, abstractmethod



# SECTION 1 — INGREDIENT STORE (Encapsulation)

class IngredientStore:
    """
    Manages machine ingredient levels with private attributes.
    Demonstrates ENCAPSULATION via properties and validation.
    """

    def __init__(self, coffee_beans=500, milk=1000, hot_water=2000, matcha=200):
        # Private attributes — accessed only via properties
        self.__coffee_beans = coffee_beans   # grams
        self.__milk         = milk           # ml
        self.__hot_water    = hot_water      # ml
        self.__matcha       = matcha         # grams

  
    @property
    def coffee_beans(self): return self.__coffee_beans

    @property
    def milk(self): return self.__milk

    @property
    def hot_water(self): return self.__hot_water

    @property
    def matcha(self): return self.__matcha

    
    def coffee_beans(self, value):
        if value < 0:
            raise ValueError("Coffee beans cannot be negative.")
        self.__coffee_beans = value

    @milk.setter
    def milk(self, value):
        if value < 0:
            raise ValueError("Milk cannot be negative.")
        self.__milk = value

    @hot_water.setter
    def hot_water(self, value):
        if value < 0:
            raise ValueError("Hot water cannot be negative.")
        self.__hot_water = value

    @matcha.setter
    def matcha(self, value):
        if value < 0:
            raise ValueError("Matcha cannot be negative.")
        self.__matcha = value

    def consume(self, coffee_beans=0, milk=0, hot_water=0, matcha=0):
        """Deduct ingredients; raises error if stock is insufficient."""
        if self.__coffee_beans < coffee_beans:
            raise RuntimeError("Not enough coffee beans!")
        if self.__milk < milk:
            raise RuntimeError("Not enough milk!")
        if self.__hot_water < hot_water:
            raise RuntimeError("Not enough hot water!")
        if self.__matcha < matcha:
            raise RuntimeError("Not enough matcha!")

        self.__coffee_beans -= coffee_beans
        self.__milk         -= milk
        self.__hot_water    -= hot_water
        self.__matcha       -= matcha

    def status(self):
        print("\n  📦  Ingredient Levels")
        print(f"      ☕ Coffee Beans : {self.__coffee_beans}g")
        print(f"      🥛 Milk         : {self.__milk}ml")
        print(f"      💧 Hot Water    : {self.__hot_water}ml")
        print(f"      🍵 Matcha       : {self.__matcha}g")



# SECTION 2 — ABSTRACT BASE CLASS (Abstraction)


class Beverage(ABC):
    """
    Abstract base class for ALL beverages.
    Demonstrates ABSTRACTION — forces every subclass to implement
    prepare(), add_ingredients(), and serve().
    """

    def __init__(self, name: str, store: IngredientStore):
        self.name  = name
        self.store = store

    @abstractmethod
    def prepare(self):
        """Define the beverage-specific preparation steps."""
        pass

    @abstractmethod
    def add_ingredients(self, **kwargs):
        """Consume required ingredients from the store."""
        pass

    @abstractmethod
    def serve(self):
        """Print the final serving message."""
        pass

    # Concrete helper shared by all beverages
    def _banner(self, emoji="☕"):
        line = "─" * 44
        print(f"\n  {line}")
        print(f"  {emoji}  Preparing your {self.name} …")
        print(f"  {line}")



# SECTION 3 — COFFEE HIERARCHY (Inheritance + Polymorphism)


class Espresso(Beverage):
    """
    Base coffee class. All espresso-based drinks inherit from here.
    Demonstrates BASE INHERITANCE and METHOD OVERRIDING.
    """

    # Overloading simulated via default keyword args
    def add_ingredients(self, coffee_beans=18, hot_water=30, milk=0, matcha=0):
        self.store.consume(
            coffee_beans=coffee_beans,
            hot_water=hot_water,
            milk=milk,
            matcha=matcha
        )
        print(f"      + {coffee_beans}g coffee beans ground")
        print(f"      + {hot_water}ml hot water for extraction")
        if milk:
            print(f"      + {milk}ml milk added")

    def prepare(self):                          # METHOD OVERRIDING
        self._banner("☕")
        print("  1. Grind fresh coffee beans.")
        print("  2. Tamp grounds into portafilter.")
        print("  3. Extract espresso shot under pressure.")
        self.add_ingredients()

    def serve(self):
        print(f"\n  ✅  Your {self.name} is ready! Enjoy the bold shot.\n")




class Americano(Espresso):
    """Espresso diluted with hot water. Inherits from Espresso."""

    def add_ingredients(self, coffee_beans=18, hot_water=120, milk=0, matcha=0):
        # Calls parent signature with more water
        super().add_ingredients(
            coffee_beans=coffee_beans,
            hot_water=hot_water,
            milk=milk,
            matcha=matcha
        )
        print(f"      + {hot_water - 30}ml extra hot water poured over shot")

    def prepare(self):                          # METHOD OVERRIDING
        self._banner("☕")
        print("  1. Pull a double espresso shot.")
        print("  2. Dilute with hot water for a smoother taste.")
        self.add_ingredients()

    def serve(self):
        print(f"\n  ✅  Your {self.name} is ready! Smooth and rich.\n")




class MilkCoffee(Espresso):
    """
    Intermediate abstract-like class for espresso + steamed milk drinks.
    Demonstrates multi-level INHERITANCE.
    """

    def _steam_milk(self, amount: int):
        print(f"  4. Steam and froth {amount}ml of milk to silky texture.")

    def add_ingredients(self, coffee_beans=18, hot_water=30, milk=150, matcha=0):
        super().add_ingredients(
            coffee_beans=coffee_beans,
            hot_water=hot_water,
            milk=milk,
            matcha=matcha
        )

    def prepare(self):                          # METHOD OVERRIDING
        self._banner("🥛")
        print("  1. Grind coffee beans.")
        print("  2. Extract espresso shot.")
        print("  3. Steam milk.")
        self.add_ingredients()

    def serve(self):
        print(f"\n  ✅  Your {self.name} is ready! Creamy perfection.\n")


class Latte(MilkCoffee):
    """Espresso + a generous pour of steamed milk. Inherits MilkCoffee."""

    def add_ingredients(self, coffee_beans=18, hot_water=30, milk=200, matcha=0):
        super().add_ingredients(
            coffee_beans=coffee_beans,
            hot_water=hot_water,
            milk=milk,
            matcha=matcha
        )

    def prepare(self):                          # METHOD OVERRIDING
        self._banner("🥛")
        print("  1. Grind coffee beans finely.")
        print("  2. Extract a single espresso shot.")
        print("  3. Steam 200ml milk until velvety.")
        print("  4. Pour milk gently over espresso, creating latte art.")
        self.add_ingredients()

    def serve(self):
        print(f"\n  ✅  Your {self.name} is ready! Silky and smooth.\n")


class Cappuccino(MilkCoffee):
    """Equal thirds: espresso, steamed milk, foam. Inherits MilkCoffee."""

    def add_ingredients(self, coffee_beans=18, hot_water=30, milk=120, matcha=0):
        super().add_ingredients(
            coffee_beans=coffee_beans,
            hot_water=hot_water,
            milk=milk,
            matcha=matcha
        )

    def prepare(self):                          # METHOD OVERRIDING
        self._banner("🥛")
        print("  1. Grind beans for a rich double shot.")
        print("  2. Pull the espresso shot.")
        print("  3. Steam 80ml milk — keep lots of microfoam.")
        print("  4. Pour equal parts: espresso / milk / foam.")
        print("  5. Dust with a pinch of cocoa powder.")
        self.add_ingredients()

    def serve(self):
        print(f"\n  ✅  Your {self.name} is ready! Bold and frothy.\n")


class Mocha(MilkCoffee):
    """Espresso + chocolate + steamed milk. Inherits MilkCoffee."""

    def add_ingredients(self, coffee_beans=18, hot_water=30, milk=160, matcha=0):
        super().add_ingredients(
            coffee_beans=coffee_beans,
            hot_water=hot_water,
            milk=milk,
            matcha=matcha
        )

    def prepare(self):                          # METHOD OVERRIDING
        self._banner("🍫")
        print("  1. Grind coffee beans.")
        print("  2. Extract espresso shot.")
        print("  3. Stir in 2 tbsp chocolate syrup.")
        print("  4. Steam 160ml milk and combine.")
        print("  5. Top with whipped cream and chocolate drizzle.")
        self.add_ingredients()

    def serve(self):
        print(f"\n  ✅  Your {self.name} is ready! Chocolatey indulgence.\n")


# ─────────────────────────────────────────────────────────────
# SECTION 4 — TEA HIERARCHY (Separate Inheritance Branch)


class Tea(Beverage):
    """
    Abstract base for tea beverages — separate branch from Coffee.
    Demonstrates MULTIPLE INHERITANCE TREES.
    """

    def add_ingredients(self, hot_water=200, milk=0, matcha=0, coffee_beans=0):
        self.store.consume(
            hot_water=hot_water,
            milk=milk,
            matcha=matcha
        )
        print(f"      + {hot_water}ml hot water")
        if milk:
            print(f"      + {milk}ml milk")
        if matcha:
            print(f"      + {matcha}g matcha powder")

    def prepare(self):                          # METHOD OVERRIDING
        self._banner("🍵")
        print("  1. Heat water to the correct temperature.")
        print("  2. Steep the tea.")
        self.add_ingredients()

    def serve(self):
        print(f"\n  ✅  Your {self.name} is ready! Calm and refreshing.\n")


class Matcha(Tea):
    """Ceremonial matcha whisked with hot water. Inherits Tea."""

    def add_ingredients(self, hot_water=150, milk=100, matcha=8, coffee_beans=0):
        super().add_ingredients(
            hot_water=hot_water,
            milk=milk,
            matcha=matcha
        )

    def prepare(self):                          # METHOD OVERRIDING
        self._banner("🍵")
        print("  1. Sift 8g of ceremonial-grade matcha powder.")
        print("  2. Add 150ml of 80 °C water (never boiling).")
        print("  3. Whisk in a 'W' motion until frothy.")
        print("  4. Steam 100ml milk and pour gently.")
        self.add_ingredients()

    def serve(self):
        print(f"\n  ✅  Your {self.name} is ready! Earthy and vibrant.\n")


class GreenTea(Tea):
    """Classic steeped green tea. Inherits Tea."""

    def add_ingredients(self, hot_water=250, milk=0, matcha=0, coffee_beans=0):
        super().add_ingredients(hot_water=hot_water)
        print("      + 1 green tea bag")

    def prepare(self):                          # METHOD OVERRIDING
        self._banner("🍵")
        print("  1. Heat water to 75 °C (green tea requires lower temp).")
        print("  2. Place green tea bag in cup.")
        print("  3. Pour hot water and steep for 2–3 minutes.")
        print("  4. Remove bag — do NOT over-steep.")
        self.add_ingredients()

    def serve(self):
        print(f"\n  ✅  Your {self.name} is ready! Light and antioxidant-rich.\n")



# SECTION 5 — COFFEE MACHINE (Orchestrator)


class CoffeeMachine:
    """
    Main machine class — manages the store and dispatches orders.
    Acts as the public interface for the entire system.
    """

    MENU = {
        "1": "Espresso",
        "2": "Americano",
        "3": "Latte",
        "4": "Cappuccino",
        "5": "Mocha",
        "6": "Matcha",
        "7": "Green Tea",
    }

    def __init__(self):
        self.__store = IngredientStore()        # Encapsulated store
        self.__builders = {                     # Factory map
            "1": lambda: Espresso("Espresso",   self.__store),
            "2": lambda: Americano("Americano", self.__store),
            "3": lambda: Latte("Latte",         self.__store),
            "4": lambda: Cappuccino("Cappuccino", self.__store),
            "5": lambda: Mocha("Mocha",         self.__store),
            "6": lambda: Matcha("Matcha",       self.__store),
            "7": lambda: GreenTea("Green Tea",  self.__store),
        }

    def _print_menu(self):
        print("\n" + "═" * 46)
        print("  ☕  WELCOME TO THE PYTHON COFFEE MACHINE  ☕")
        print("═" * 46)
        for key, name in self.MENU.items():
            print(f"   [{key}]  {name}")
        print("   [8]  Check Ingredient Levels")
        print("   [0]  Exit")
        print("═" * 46)

    def make_beverage(self, choice: str):
        """
        Polymorphic dispatch — calls prepare() + serve() on any Beverage.
        The SAME call produces different behaviour for every drink.
        """
        if choice not in self.__builders:
            print("  ⚠️  Invalid choice. Please try again.")
            return

        beverage: Beverage = self.__builders[choice]()
        try:
            beverage.prepare()      # Polymorphic — each class has its own
            beverage.serve()        # Polymorphic — each class has its own
        except RuntimeError as e:
            print(f"\n  ❌  Machine error: {e}\n")

    def run(self):
        """Interactive REPL loop."""
        print("\n  🔌  Machine powered on. Warming up …")
        while True:
            self._print_menu()
            choice = input("  Your choice: ").strip()
            if choice == "0":
                print("\n  👋  Thank you for using the Coffee Machine. Goodbye!\n")
                break
            elif choice == "8":
                self.__store.status()
            else:
                self.make_beverage(choice)



# SECTION 6 — DEMO (non-interactive, shows all beverages)


def demo():
    """
    Runs every beverage once to demonstrate the full OOP system
    without needing keyboard input.
    """
    store = IngredientStore(
        coffee_beans=500,
        milk=2000,
        hot_water=5000,
        matcha=200
    )

    beverages = [
        Espresso("Espresso",     store),
        Americano("Americano",   store),
        Latte("Latte",           store),
        Cappuccino("Cappuccino", store),
        Mocha("Mocha",           store),
        Matcha("Matcha",         store),
        GreenTea("Green Tea",    store),
    ]

    print("\n" + "═" * 46)
    print("  ☕  COFFEE MACHINE OOP DEMO — ALL BEVERAGES")
    print("═" * 46)

    for bev in beverages:
        bev.prepare()   # ← Polymorphism: same call, unique behaviour
        bev.serve()

    print("\n  📦  Final ingredient levels after all orders:")
    store.status()
    print()



if __name__ == "__main__":
    import sys

    if "--demo" in sys.argv:
        demo()
    else:
        machine = CoffeeMachine()
        machine.run()
