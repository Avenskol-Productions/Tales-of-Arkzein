from components.ai import HostileEnemy
from components import consumable, equippable
from components.equipment import Equipment
from components.fighter import Fighter
from components.inventory import Inventory
from components.level import Level
from entity import Actor, Item

player = Actor(
    char="@",
    color=(100, 100, 100),
    name="Player",
    ai_cls=HostileEnemy,
    equipment=Equipment(),
    fighter=Fighter(hp=25, base_defense=0, base_power=1),
    inventory=Inventory(capacity=26),
    level=Level(level_up_base=200),
)
# Mobs
mob1 = Actor(
    char="w",
    color=(100, 100, 100),
    name="Wolf",
    ai_cls=HostileEnemy,
    equipment=Equipment(),
    fighter=Fighter(hp=25, base_defense=0, base_power=1),
    inventory=Inventory(capacity=0),
    level=Level(xp_given=5),
)
mob2 = Actor(
    char="h",
    color=(100, 75, 75),
    name="Human",
    ai_cls=HostileEnemy,
    equipment=Equipment(),
    fighter=Fighter(hp=50, base_defense=0, base_power=1),
    inventory=Inventory(capacity=0),
    level=Level(xp_given=10),
)
mob3 = Actor(
    char="B",
    color=(100, 75, 75),
    name="Beastman",
    ai_cls=HostileEnemy,
    equipment=Equipment(),
    fighter=Fighter(hp=75, base_defense=0, base_power=1),
    inventory=Inventory(capacity=0),
    level=Level(xp_given=15),
)
mob4 = Actor(
    char="T",
    color=(100, 75, 75),
    name="Troll",
    ai_cls=HostileEnemy,
    equipment=Equipment(),
    fighter=Fighter(hp=100, base_defense=0, base_power=1),
    inventory=Inventory(capacity=0),
    level=Level(xp_given=20),
)
#Items
##Armor
Armor1 = Item(
    char="[",
    color=(100, 100, 100),
    name="Explorer's Clothing",
    equippable=equippable.Armor_Explorer(),
)
Armor2 = Item(
    char="[",
    color=(100, 75, 50),
    name="Leather Armor",
    equippable=equippable.Armor_Leather(),
)
Armor3 = Item(
    char="[",
    color=(100, 100, 75),
    name="Studded Leather Armor",
    equippable=equippable.Armor_Leather_Studded(),
)
Armor4 = Item(
    char="[",
    color=(100, 100, 100),
    name="Chain Shirt",
    equippable=equippable.Armor_Chain(),
)
##Potions
Potion1 = Item(
    char="!",
    color=(100, 0, 0),
    name="Lesser Health Potion",
    consumable=consumable.HealingConsumable(amount=25),
)
Potion2 = Item(
    char="!",
    color=(0, 0, 100),
    name="Lesser Mana Potion",
    consumable=consumable.HealingConsumable(amount=25),
)
Potion3 = Item(
    char="!",
    color=(100, 75, 0),
    name="Greater Health Potion",
    consumable=consumable.HealingConsumable(amount=50),
)
Potion4 = Item(
    char="!",
    color=(0, 75, 100),
    name="Greater Mana Potion",
    consumable=consumable.HealingConsumable(amount=50),
)
##Scrolls
Scroll1 = Item(
    char="~",
    color=(50, 100, 75),
    name="Scroll of Confusion",
    consumable=consumable.ConfusionConsumable(number_of_turns=10),
)
Scroll2 = Item(
    char="~",
    color=(50, 75, 100),
    name="Scroll of Lightning",
    consumable=consumable.LightningDamageConsumable(damage=25, maximum_range=5),
)
Scroll3 = Item(
    char="~",
    color=(100, 75, 50),
    name="Scroll of Fire",
    consumable=consumable.FireballDamageConsumable(damage=25, radius=3),
)
##Weapons
Weapon1 = Item(
    char="/",
    color=(100, 100, 100),
    name="Dagger",
    equippable=equippable.Dagger()
)
Weapon2 = Item(
    char="/",
    color=(100, 100, 100),
    name="Battle Axe",
    equippable=equippable.Axe_Battle()
)
Weapon3 = Item(
    char="/",
    color=(100, 100, 100),
    name="Bastard Sword",
    equippable=equippable.Sword_Bastard()
)
Weapon4 = Item(
    char="/",
    color=(100, 100, 100),
    name="Bastard Sword",
    equippable=equippable.Sword_Falchion()
)