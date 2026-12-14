from Character import Character

# Creating Characters
nova = Character("Nova", "warrior", 20)
ember = Character("Ember", "mage", 25)
ash = Character("Ash", "archer", 15)

characters = [nova, ember, ash]

# Making function for choosing character since imma be using it a lot
# Subtract one from character selection since index starts at 0
def choose_character():
    for i, character in enumerate(characters):
        print(f"{i+1}. {character.name}")
    print()
    person = input("Choose a character(number): ")
    person = characters[int(person)-1]
    return person

# Entering Main Menu
while True:
    print()
    print("ADVENTURE ARENA")
    print()
    print("1. View all characters")
    print("2. Attack another character")
    print("3. Use a potion")
    print("4. Train a character")
    print("5. Rest a character")
    print("6. Edit a character's profile")
    print("7. Exit")
    print()
    choice = input("Enter choice: ")

    # Show info
    if choice == "1":
        for character in characters:
            character.show_info()

    # Attack character
    # Subtract one from character selection because index starts at 0
    elif choice == "2":
        for i, character in enumerate(characters):
            print(f"{i+1}. {character.name}")
        print()
        attacker = input("Choose an attacker(number): ")
        target = input("Choose a target(number): ")
        print()
        if attacker == target:
            print("Cannot attack self")
        else:
            attacker = int(attacker)
            target = int(target)
            attacker = characters[attacker-1]
            target = characters[target-1]
            attacker.attack(target)

    # Use potion
    elif choice == "3":
        person = choose_character()
        person.use_potion()

    # Train
    elif choice == "4":
        person = choose_character()
        person.train()

    # Rest
    elif choice == "5":
        person = choose_character()
        person.rest()

    # Edit profile
    elif choice == "6":
        person = choose_character()
        print("EDIT CHARACTER PROFILE")
        print()
        print("1. Change name")
        print("2. Change role")
        print("3. Change attack power")
        print("4. Return to main menu")
        print()
        option = input("Choose an option(number): ")

    # Change name
        if option == "1":
            new_name = input("Input new name:" )
            if new_name.strip() == "":
                print("Cannot change to empty name")
            else:
                person.change_name(new_name)

    # Change role
        elif option == "2":
            role = input("Enter new role: ")
            person.change_role(role)

    # Change attack power
        elif option == "3":
            new_attack = input("Enter new attack power: ")
            if isinstance(int(new_attack), int):
                person.change_attack_power(int(new_attack))
            else:
                print("Could not change attack power. ")

    # Exit
    elif choice == "7":
        print("FINALLY. BYEEE")
        break

'''
1. The name of my class is Character. Three variables it refers to is name, role, and attack power.
2. In nova.attack(ember), the self is nova and target is ember.
3. Ash's health statys the same when Nova attacks Ember because Ash wasn't attacked (what). Each character has their own individual HP.
4. When a character with 10 health takes 25 dmg, their HP drops to 0 and they are knocked out.
5. After nova.change_name("Blaze"), the menu still displays Blaze because when the program prints out the name, it prints out nova.name or self.name, and "Blaze" is stored in there.
'''