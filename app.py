import random

class Character:
    def __init__(self, name: str, strength: int, defence: int, special_name: str, special_dmg: int, special_stamina: int):
        self.__health = 100
        self.name = name
        self.strength = strength
        self.defence = defence
        self.special_name = special_name
        self.special_dmg = special_dmg
        self.special_stamina = special_stamina
    
    def get_health(self):
        return self.__health
    
    def block(self, enemy, attack_dmg):
        buff = random.randint(1, 10)
        reduced_dmg = max(0, attack_dmg - (self.defence + buff))
        print(f"{self.name} blocked {enemy.name}'s oncoming attack! The damage was reduced to {reduced_dmg}")
        return reduced_dmg
    
    def attack(self, enemy):
        attack_dmg = self.strength
        print(f"{self.name} attacks {enemy.name} for {attack_dmg} damage!")
        enemy.take_damage(self, attack_dmg)

    def special_attack(self, enemy):
        if self.special_stamina <= 0:
            print(f"{self.name} has no stamina left for a special attack!")
            return
        self.special_stamina -= 1
        print(f"{self.name} hits {enemy.name} with {self.special_name} for {self.special_dmg} damage!")
        enemy.take_damage(self, self.special_dmg)
    
    def reduce_health(self, dmg):
        self.__health = max(0, self.__health - dmg)
        if dmg > 0:
            print(f"{self.name} took {dmg} damage")
        

    def take_damage(self, enemy, damage_taken):
        chance_to_defend = random.randint(1,20)

        if chance_to_defend <= 10:
            reduced_dmg = self.block(enemy, damage_taken)
            self.reduce_health(reduced_dmg)
        else:
            self.reduce_health(damage_taken)

        if self.get_health() <= 0:
                print(f"The incoming attack was overwhelming! {self.name} has been wiped out!!")
        

class BlackPanther(Character):
    def __init__(self, name="Black Panther",
      strength=85,
      defence=70,
      special_name="Vibranium Claws",
      special_dmg=120, special_stamina=2):
        super().__init__(name, strength, defence, special_name, special_dmg, special_stamina)

class RedSkull(Character):
    def __init__(self, name="Red Skull",
      strength=76,
      defence=85,
      special_name="Mean Stare",
      special_dmg=100, special_stamina=1):
        super().__init__(name, strength, defence, special_name, special_dmg, special_stamina)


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
        print(f"2. Special Attack ({player.special_name})")

        action = input("> ")

        if action == "1":
            player.attack(enemy)
        elif action == "2":
            player.special_attack(enemy)
        else:
            print("Invalid choice, skipping turn.")
            continue

        if enemy.get_health() <= 0:
            print(f"\n{enemy.name} has been defeated! {player.name} wins!")
            break

        if enemy.special_stamina > 0 and random.random() < 0.3:
            enemy.special_attack(player)
        else:
            enemy.attack(player)

        if player.get_health() <= 0:
            print(f"\n{player.name} has been defeated! {enemy.name} wins!")
            break


game()