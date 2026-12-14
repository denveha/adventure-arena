class Character:
    # Initialize Character with basic things
    def __init__(self,name="Anonymous",role="warrior",attack_power=1):
        self.name = name
        self.role = role
        self.attack_power = attack_power
        self.health = 100
        self.potions = 2

    # Print out character information
    def show_info(self):
        print(f"{self.name} | {self.role} | Health {self.health}/100 | Attack {self.attack_power} | Potions {self.potions}")

    # Attack another character. Target is another character
    def attack(self, target):
        if self.health == 0:
            print(f"Cannot attack. {self.name} is dead")
        elif target.health == 0:
            print(f"Cannot attack. {target.name} is dead")
        else:
            target.health = max(target.health - self.attack_power, 0)
            print(f"{self.name} attacked {target.name}")
            print(f"{target.name}'s HP: {target.health}/100")
            if target.health == 0:
                print(f"{target.name} was knocked out.")

    # Use a potion
    def use_potion(self):
        if self.health == 0 or self.health == 100 or self.potions == 0:
            print("Cannot use potion")
        else:
            self.potions -= 1
            self.health = min(self.health + 25, 100)
            print(f"Health: {self.health}")
            print(f"Remaining potions: {self.potions}")

    # Get stronger
    def train(self):
        if self.health == 0:
            print("Need to rest first")
        else:
            self.attack_power = min(self.attack_power + 5, 50)
            print("Traning success")
            print("New attack power:", self.attack_power)

    # Rest for hp
    def rest(self):
        self.health = min(self.health+30, 100)
        print("Current Health:", self.health)

    # Change character name
    def change_name(self, new_name):
        new_name = new_name.strip()
        if new_name == "":
            print("Rejected empty name")
        else:
            self.name = new_name

    # Change character role
    def change_role(self, new_role):
        new_role = new_role.strip().lower()
        if new_role == "warrior" or new_role == "mage" or new_role == "archer":
            self.role = new_role
        else:
            print("Error. Role not changed")

    # Change character attack power
    def change_attack_power(self, new_power):
        if new_power >= 1 and new_power <= 50:
            self.attack_power = new_power
        else:
            print("Please enter between 1 and 50")