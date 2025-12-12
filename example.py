health = 100
strength = 100
print("Current health ", health)
print("Current strength ", strength)

choice = input("Do you pick up the Potion, the Sword, or the Poison? ").lower()

health = 50
# If the user chooses the Potion, they'll get +20 extra health
# If the user chooses the Sword, they'll get +20 strength
# If the user chooses the Poison, they'll lose 20 health.

if choice == "potion":
  health = health + health
elif choice == "sword":
  strength = strength + 20
elif choice == "poison":
  health = health - 20
elif choice == "shield":
  strength = strength + 10
else:
  print("Didn't choose any of the 3 options. Oh NO!")
  health = health - 50
  strength = strength - 50

print("Current health ", health)
print("Current strength ", strength)