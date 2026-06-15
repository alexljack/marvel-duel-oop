import random

class Character:
    def __init__(self, name: str, strength: int, defence: int, specialName: str, specialDmg: int):
        self.__health = 100
        self.name = name
        self.strength = strength
        self.defence = defence
        self.specialName = specialName
        self.specialDmg = specialDmg
    
    def get_health(self):
        return self.__health
    
    def block(self, enemy, attackDmg):
        buff = random.randint(1, 10)
        reducedDmg = max(0, attackDmg - (self.defence + buff))
        print(f"{self.name} blocked! {enemy.name}'s oncoming attack. The damage was reduced to {reducedDmg}")
        return reducedDmg
    
    def attack(self, enemy):
        attackDmg = self.strength
        print(f"{self.name} attacks {enemy.name} for {attackDmg} damage!")
        enemy.take_damage(self, attackDmg)

    def special_attack(self, enemy):
        specialDmg = self.specialDmg
        print(f"{self.name} hits {enemy.name} with a devastating blow for {specialDmg} damage!")
        enemy.take_damage(self, specialDmg)
        

    def take_damage(self, enemy, damageTaken):
        chanceToDefend = random.randint(1,20)
        if chanceToDefend <= 12:
            reducedDmg = self.block(enemy, damageTaken)
            self.__health -= reducedDmg
        else:
            self.__health -= damageTaken
            print(f"{self.name} took {damageTaken} damage")
        if self.get_health() <= 0:
                print(f"The incoming attack was overwhelming, you've been wiped out")
        

class BlackPanther(Character):
    def __init__(self, name="Black Panther",
      strength=85,
      defence=70,
      specialName="Vibranium Claws",
      specialDmg=120):
        super().__init__(name, strength, defence, specialName, specialDmg)

class RedSkull(Character):
    def __init__(self, name="Red Skull",
      strength=76,
      defence=85,
      specialName="Mean Stare",
      specialDmg=100):
        super().__init__(name, strength, defence, specialName, specialDmg)


def game():
    print("Welcome to the Marvel Text Game!")
    print("Choose your character:")
    print("1. Black Panther")
    print("2. Red Skull")

    choice = input("> ")

    if choice == "1":
        player = BlackPanther()
        enemy = RedSkull()
    elif choice == "2":
        player = RedSkull()
        enemy = BlackPanther()
    else:
        print("Invalid choice.")
        return

    print(f"\nYou are {player.name}. Your enemy is {enemy.name}. Fight!\n")

    while player.get_health() > 0 and enemy.get_health() > 0:
        print(f"\n--- Your health: {player.get_health()} | {enemy.name}'s health: {enemy.get_health()} ---")
        print("What will you do?")
        print("1. Attack")
        print(f"2. Special Attack ({player.specialName})")

        action = input("> ")

        if action == "1":
            player.attack(enemy)
        elif action == "2":
            player.special_attack(enemy)
        else:
            print("Invalid choice, skipping turn.")

        if enemy.get_health() <= 0:
            print(f"\n{enemy.name} has been defeated! {player.name} wins!")
            break

        enemy.attack(player)

        if player.get_health() <= 0:
            print(f"\n{player.name} has been defeated! {enemy.name} wins!")
            break


game()