import random 
import time
# Base Character class
class Character:
    def __init__(self, name, health, attack_power):
        self.name = name
        self.health = health
        self.attack_power = attack_power
        self.max_health = health  

    def attack(self, opponent):
        damage = random.randrange(1, self.attack_power)
        opponent.health -= damage 
        print(f"{self.name} attacks {opponent.name} for {damage} damage!")
        if opponent.health <= 0:
            print(f"{opponent.name} has been defeated!")

    def display_stats(self):
        print(f"{self.name}'s Stats - Health: {self.health}/{self.max_health}, Attack Power: {self.attack_power}")

    def heal(self):
        if self.health < self.max_health:
            self.health = self.max_health
            print(f"{self.name} health has been restored to {self.health}")
        else:
            print(f"Can't restored health, {self.health} and {self.max_health} is the same")

# Warrior class (inherits from Character)
class Warrior(Character):
    def __init__(self, name):
        super().__init__(name, health=140, attack_power=25)
        self.used_battleCry = False 

    def burn(self, opponent):
        if self.health < 20:
            opponent.health -=50
            print(f"{opponent.name}, has been burned by {self.name}‼️")
        else:
            print(f"{self.name}, you are not qualified yet to burn {opponent.name}")

    def battleCry(self, opponent):
        if not self.used_battleCry:  # if ability not yet used
            boost_power = self.attack_power + 50
            opponent.health -= boost_power
            self.used_battleCry = True  # mark as used
            print(f"⚔️ Battle Cry! {self.name} attacks {opponent.name} for {boost_power} damage!")
        else:
            print(f"{self.name} has already used Battle Cry and cannot use it again!")

# Mage class (inherits from Character)
class Mage(Character):
    def __init__(self, name, mana=50):
        super().__init__(name, health=100, attack_power=35)
        self.mana = mana
    def powerEvade(self, opponent):
        if self.mana >= 10:
            opponent.attack_power -=1
            self.health +=1
            self.mana -= 10
            print(f"{opponent.name}, attacks itself and {self.name} health has been increased to {self.health}")
        else:
            print(f"Unable to use magic, there is no more mana!😔")

    def manaShield(self):
        if self.health <=20 and self.mana > 0:
            heal_power = min(self.mana, self.max_health - self.health)
            self.health = heal_power
            self.mana -= heal_power
            print(f"{self.name}, yaay...your health has been increased to {self.health}")
        else:
            print("Unqualify to use mana Shield") 

# EvilWizard class (inherits from Character)
class EvilWizard(Character):
    def __init__(self, name):
        super().__init__(name, health=150, attack_power=15)

    def regenerate(self):
        self.health += 5
        print(f"{self.name} regenerates 5 health! Current health: {self.health}")

# Create Archer class
class Archer(Character):
    def __init__(self, name, health, attack_power):
        super().__init__(name, health, attack_power)

    def quickShot(self, opponent):
        if self.attack_power > 0:
            damage = random.randint(1, self.attack_power) * 2  
            opponent.health -= damage
            print(f"{self.name} fires a Quick Shot! {opponent.name} takes {damage} damage!")
        else:
            print(f"{self.name} is too weak to use Quick Shot.")


    def evade(self, opponent):
        chance = random.random()  # random float between 0 and 1
        if chance < 0.5:  # 50% chance to dodge
            print(f"{self.name} swiftly evades {opponent.name}'s attack!")
        else:
            print(f"{self.name} failed to evade {opponent.name}'s attack!")
            opponent.attack(self)  # opponent gets to attack normally

# Create Paladin class 
class Paladin(Character):
    def __init__(self, name, health, attack_power):
        super().__init__(name, health, attack_power)

    def holyStrike(self, opponent):
        bonus_damage = 20
        if self.attack_power > 0:
            bonus_damage = self.attack_power + 10
            opponent.health -= bonus_damage
            print(f"{self.name}, causes extra damage to {opponent.name}")
        else:
            print(f"Unable to cause bonus damage, {self.name} is too weak")

    def divineShield(self, opponent):
        if self.health <=20:
            reduced_damage = max(1, opponent.attack_power)
            self.health -= reduced_damage
            print(f"{self.name} blocks with Divine Shield! Damage reduced to {reduced_damage}")
            print(f"{self.name}'s health is  now {self.health}/{self.max_health}")
        else:
            print("Unable to block attack")

def create_character():
    print("Choose your character class:")
    print("1. Warrior")
    print("2. Mage")
    print("3. Archer") 
    print("4. Paladin")  

    class_choice = input("Enter the number of your class choice: ")
    name = input("Enter your character's name: ")

    if class_choice == '1':
        return Warrior(name)
    elif class_choice == '2':
        return Mage(name)
    elif class_choice == '3':
        return Archer(name)
    elif class_choice == '4':
        return Paladin(name)
    else:
        print("Invalid choice. Defaulting to Warrior.")
        return Warrior(name)

def battle(player, wizard):
    while wizard.health > 0 and player.health > 0:
        print("\n--- Your Turn ---")
        print("1. Attack")
        print("2. Use Special Ability")
        print("3. Heal")
        print("4. View Stats")

        choice = input("Choose an action: ")

        if choice == '1':
            player.attack(wizard)

        elif choice == '2':
            # Warrior abilities
            if isinstance(player, Warrior):
                print("1. Burn (use when near death)")
                print("2. Battle Cry (power boost, once)")
                sub_choice = input("Choose: ")
                if sub_choice == '1':
                    player.burn(wizard)
                elif sub_choice == '2':
                    player.battleCry(wizard)

            # Mage abilities
            elif isinstance(player, Mage):
                print("1. Power Evade (reduce opponent attack, heal)")
                print("2. Mana Shield (convert mana into health)")
                sub_choice = input("Choose: ")
                if sub_choice == '1':
                    player.powerEvade(wizard)
                elif sub_choice == '2':
                    player.manaShield()

            # Archer abilities
            elif isinstance(player, Archer):
                print("1. Quick Shot (extra arrow attack)")
                print("2. Evade (dodge enemy attack)")
                sub_choice = input("Choose: ")
                if sub_choice == '1':
                    player.quickShot(wizard)
                elif sub_choice == '2':
                    player.evade(wizard)

            # Paladin abilities
            elif isinstance(player, Paladin):
                print("1. Holy Strike (bonus holy damage)")
                print("2. Divine Shield (block attack)")
                sub_choice = input("Choose: ")
                if sub_choice == '1':
                    player.holyStrike(wizard)
                elif sub_choice == '2':
                    player.divineShield(wizard)

        elif choice == '3':
            player.heal()

        elif choice == '4':
            player.display_stats()

        else:
            print("Invalid choice. Try again.")

        # Wizard's turn
        if wizard.health > 0:
            wizard.regenerate()
            wizard.attack(player)

        # End checks
        if player.health <= 0:
            print(f"{player.name} has been defeated!")
            break

    if wizard.health <= 0:
        print(f"The wizard {wizard.name} has been defeated by {player.name}!")

def main():
    player = create_character()
    wizard = EvilWizard("The Dark Wizard")
    battle(player, wizard)

if __name__ == "__main__":
    main()
