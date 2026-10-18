turns = 0
import random
monster_health = 400
ineffective = [random.randint(1, 100) for _ in range(15)]
risky_ineffective = [random.randint(50, 100) for _ in range(25)]
def calculate_combat(raw_damage):
    if raw_damage in ineffective or raw_damage in risky_ineffective:
        final_damage = 0
        attack_type = "ineffective Attack! 🤣"
    elif raw_damage > 100:
        final_damage = 0
        attack_type = "Too high, you missed 😨"
    elif raw_damage > 50:
        final_damage = raw_damage * 3
        attack_type = "Super Effective Attack! 🔥"    
    elif raw_damage > 25:
        final_damage = raw_damage * 2
        attack_type = "Effective Attack! ⚡"    
    else:
        final_damage = raw_damage
        attack_type = "Normal Attack. ⚔️"
    return final_damage, attack_type
while monster_health > 0:
  try:
    user_input = int(input("How much damage: "))
  except ValueError:
    print("That wasn't a number, bro. Try again.🙄")
    continue

  damage_dealt, combat_label = calculate_combat(user_input)
  turns += 1
  monster_health = max(0, monster_health - damage_dealt)

  print("----------------------------")
  print(f"Type: {combat_label}")
  print(f"Total Damage Output: {damage_dealt}")
  print(f"Monster health remaining: {monster_health}")
  print("----------------------------")
print(f"you beat the monster in {turns} turns")