#******************************************************************************
# Author:           Robin Ellis
# Assignment:       Assignment 04
# Date:             11/30/2025
# Description:      For the tabletop roleplaying game Pathfinder, use a given
#                   character's "attack bonus" and a target's "armor class",
#                   and optionally target cover and concealment to calculate
#                   the chance for the character to hit their target, making
#                   use of functions, a menu, input validation, and parallel 
#                   lists.
# Revisions:        A01.1 - Initial assignment, simple calculation
#                   A02.1 - Refactorized, modified bonus input to use name
#                   A03.1 - Added input validation. Added a menu that allows
#                           re-entry of data and multiple calculations. Added
#                           support for cover and concealment.
#                   A04.1 - Added list storage for characters and targets, 
#                           with their bonus and AC respectively. Added
#                           "saved data" submenu to support operations with
#                           stored data.
# APD: https://docs.google.com/document/d/1-KEo2CEEL3bpTlpr476cEJZPLhBKFBRpVT828EBTtWQ/edit?usp=sharing
#******************************************************************************
NAME = 1
BONUS = 2
TARGET = 3
AC = 4
COVER = 5
CONCEAL = 6
CALC = 7
SAVES = 8
QUIT = 9

LOAD_CHAR = 1
LOAD_TARGET = 2
LOAD_CALC = 3
BACK = 4

import time

def main():
  names = []
  attack_bonus = []
  targets = []
  armor_class = []
  cover_type = ''
  cover_bonus = 0
  conceal_type = ''
  miss_chance = 0
  
  option = 0
  suboption = 0

  char_index = 0
  target_index = 0
  temp_char = 0
  temp_target = 0

  hit_chance = 0.0

  welcome()

  get_name(names)
  attack_bonus.append(get_bonus(names[char_index]))
  get_target(targets)
  armor_class.append(get_ac(targets[target_index]))

  display_menu(names[char_index], attack_bonus[char_index], 
               targets[target_index], armor_class[target_index], cover_type, 
               conceal_type)
  option = get_option(9)

  while option != QUIT:
    if option == NAME:
      # get_name always appends, set index to final
      # entry in case loading has occured.
      get_name(names)
      char_index = len(names) - 1
      attack_bonus.append(get_bonus(names[char_index]))
    elif option == BONUS:
      attack_bonus[char_index] = get_bonus(names[char_index])
    elif option == TARGET:
      get_target(targets)
      target_index = len(targets) - 1
      armor_class.append(get_ac(targets[target_index]))
    elif option == AC:
      armor_class[target_index] = get_ac(targets[target_index])
    elif option == COVER:
      cover_type = get_cover()
      cover_bonus = convert_cover(cover_type)
    elif option == CONCEAL:
      conceal_type = get_conceal()
      miss_chance = convert_conceal(conceal_type)
    elif option == CALC:
      hit_chance = calc_to_hit(attack_bonus[char_index], 
                               armor_class[target_index],
                               cover_bonus, miss_chance)
      display_chance(hit_chance, names[char_index], targets[target_index])
    else: # option is SAVES
      # Falls into the list submenu.
      display_saves(names, attack_bonus, char_index, targets, armor_class,
                    target_index)
      option = get_option(4)
      while option != BACK:
        if option == LOAD_CHAR:
          char_index = load(names, "character")
        elif option == LOAD_TARGET:
          target_index = load(targets, "target")
        else: # option is LOAD_CALC
          # Calculate chance to hit using temporary indexes.
          # Cover and Concealment default to none, could add prompt.
          temp_char = load(names, "character")
          temp_target = load(targets, "target")
          hit_chance = calc_to_hit(attack_bonus[temp_char], 
                                 armor_class[temp_target], 0, 0)
          display_chance(hit_chance, names[temp_char], targets[temp_target])
        display_saves(names, attack_bonus, char_index, targets, armor_class,
                      target_index)
        option = get_option(4)

    display_menu(names[char_index], attack_bonus[char_index], 
                 targets[target_index], armor_class[target_index], cover_type, 
                 conceal_type)
    option = get_option(9)

  goodbye(len(names))


def welcome():
  '''
  Prints welcome banner
  :param: none
  :return: none
  '''
  print("\nHello Pathfinder!\n")


def display_menu(name, attack_bonus, target, ac, cover, conceal):
  '''
  Displays menu choices, and for the input options, shows the current value
  already stored.
  :param name: Character name, string
  :param attack_bonus: Attack bonus, int
  :param target: Target's name, string
  :param ac: Armor class, int
  :param cover: Cover type, string
  :param conceal: Concealment type, string
  :return: none
  '''
  print("\n\n1) Enter new character" + f"{name:>28}")
  if attack_bonus >= 0:
    print("2) Update attack bonus" + f"{'+' + str(attack_bonus):>28}")
  else:
    print("2) Update attack bonus" + f"{attack_bonus:>28}")
  print("3) Enter new target" + f"{target:>31}")
  print("4) Update target AC" + f"{ac:>31}")
  if cover == '':
    print("5) Enter cover")
  else:
    cover = cover + ": +" + str(convert_cover(cover))
    print("5) Enter cover" + f"{cover:>36}")
  if conceal == '':
    print("6) Enter concealment")
  else:
    conceal = conceal + ": " + str(convert_conceal(conceal) * 100) + "%"
    print("6) Enter concealment" + f"{conceal:>30}")
  print("7) Calculate chance to hit")
  print("8) Access saved data")
  print("9) Quit")


def get_option(max):
  '''
  Gets and returns a valid user menu input in the form of an integer.
  :param max: maximum valid number, i.e. the number of menu options
  :return: menu option, int
  '''
  option = int(input("\nEnter a menu option: "))
  while option < 1 or option > 9:
    print("\nPlease enter a valid menu option.")
    option = int(input("\nEnter a menu option: "))
  return option


def get_name(names):
  '''
  Requests a character's name and appends it to the list of characters, does
  not accept empty strings or already used names.
  :param names: list of character names
  :return: none
  '''
  name = input("\nWhat is your adventurer's name?: ")
  unique = False
  i = 0

  while not unique or name == '':
    if name == '':
      print("Please give your character some credit, enter a name!")
      name = input("\nWhat is your adventurer's name?: ")
    else:
      while i < len(names):
        if name.lower() == names[i].lower():
          print("Someone else already took that name, sorry!")
          name = input("\nWhat is your adventurer's name?: ")
          i = 0
        else:
          i += 1
      unique = True
  names.append(name)


def get_target(targets):
  '''
  Requests a target's name and appends it to the list of targets, does
  not accept empty strings or already used targets.
  :param names: list of target names
  :return: none
  '''
  name = input("\nWhat is your target's name?: ")
  unique = False
  i = 0

  while not unique or name == '':
    if name == '':
      print("You can't swing at nothing, try again.")
      name = input("\nWhat is your target's name?: ")
    else:
      while i < len(targets):
        if name.lower() == targets[i].lower():
          print("You already have one of those listed, sorry!")
          name = input("\nWhat is your target's name?: ")
          i = 0
        else:
          i += 1
      unique = True
  targets.append(name)


def get_bonus(name):
  '''
  Requests and returns a character's attack bonus, with a confirmation prompt
  for anything below 0 or above 40.
  :param name: Character's name, string
  :return: attack bonus, int
  '''
  confirm = 'n' #user confirmation for unusual values
  bonus = int(input(f"\nWhat is {name}'s total attack bonus?: "))
  while (bonus < 0 or bonus > 40) and confirm == "n":
    if bonus < 0:
      confirm = get_confirm("Are you sure? That’s rather low! (y/n): ")
    else: #bonus > 40
      confirm = get_confirm("Are you sure? That’s rather high! (y/n): ")
    if confirm == "n":
      bonus = int(input(f"\nWhat is {name}'s total attack bonus?: "))
  return bonus


def get_ac(target):
  '''
  Requests and returns a target's armor class, only allowing values above 0,
  and giving a confirmation prompt for a value above 50.
  :param target: Target's name, string
  :return: armor class, int
  '''
  confirm = 'n' #user confirmation for unusual values
  ac = int(input(f"\nWhat is the armor class of the {target}?: "))
  while ac < 0 or (ac > 50 and confirm == 'n'):
    if ac > 50:
      confirm = get_confirm("Are you sure? That's rather high! (y/n): ")
    else: #ac < 0:
      print("Armor Class cannot be less than 0.")
    if confirm != 'y':
      ac = int(input(f"\nWhat is the armor class of the {target}?: "))
  return ac


def get_cover():
  '''
  Requests and returns a target's type of cover, as a string of value "none",
  "partial", "soft", "normal", or "improved". Other string values are rejected
  with the user prompted again.
  :param: none
  :return: cover type, string
  '''
  cover = input("\nWhat type of cover does the target have?"
                + "\n(Options are none, partial, soft, normal, or improved)"
                + "\nCover Type: ")
  cover = cover.lower()
  while (cover != "none"         #list syntax would be ideal here
         and cover != "partial" 
         and cover != "soft"
         and cover != "normal"
         and cover != "improved"):
    if cover == "total":
      print("\nEnemies in total cover cannot be hit at all!")
    else:
      print("\nInvalid cover type, please enter one of the listed options")
    cover = input("\nWhat type of cover does the target have?"
                + "\n(Options are none, partial, soft, normal, or improved)"
                + "\nCover Type: ")
    cover = cover.lower()
  #Convert "none" to empty string for compatibility
  if cover == "none":
    cover = ''
  return cover


def convert_cover(cover_type):
  '''
  Converts a passed category of cover into its equivilent armor class bonus.
  :param cover_type: type of cover e.g. "partial", string
  :return: armor class bonus of cover type, int
  '''
  cover_bonus = 0
  if cover_type == '':
    cover_bonus = 0
  elif cover_type == "partial":
    cover_bonus = 2
  elif cover_type == "soft":
    cover_bonus = 4
  elif cover_type == "normal":
    cover_bonus = 4
  elif cover_type == "improved":
    cover_bonus = 8
  else:
    print("Bad cover type passed")
  return cover_bonus


def get_conceal():
  '''
  Requests and returns a target's type of concealment, as a string of value 
  "none", "normal", or "total". Other string values are rejected with the user
  prompted again.
  :param: none
  :return: concealment type, string
  '''
  conceal = input("\nWhat type of concealment does the target have?"
                + "\n(Options are none, normal, or total)"
                + "\nConcealment Type: ")
  conceal = conceal.lower()
  while (conceal != "none" and conceal != "normal" and conceal != "total"):
    print("\nInvalid concealment type, please enter one of the listed options")
    conceal = input("\nWhat type of concealment does the target have?"
                + "\n(Options are none, normal, or total)"
                + "\nConcealment Type: ")
    conceal = conceal.lower()
  #Convert "none" to empty string for compatibility
  if conceal == "none":
    conceal = ''
  return conceal


def convert_conceal(conceal_type):
  '''
  Converts a passed category of concealment into its equivilent armor class 
  bonus.
  :param conceal_type: type of concealment e.g. "total", string
  :return: miss chance of cover type, float
  '''
  miss_chance = 0.0
  if conceal_type == '':
    miss_chance = 0.0
  elif conceal_type == "normal":
    miss_chance = 0.2
  elif conceal_type == "total":
    miss_chance = 0.5
  else:
    print("bad concealment type passed")
  return miss_chance


def calc_to_hit(attack_bonus, armor_class, cover_bonus, miss_chance):
  '''
  Calculates the chance to hit the target with the D20 roll, including the
  miss chance, if there is any.
  :param attack_bonus: character's attack bonus, integer
  :param armor_class: target's armor class, integer
  :param cover_bonus: target's AC bonus from cover, integer
  :param miss_chance: percentile chance to miss seperate from D20 roll, float  
  :return: chance to hit, float
  '''
  hit_chance = (21 + attack_bonus - (armor_class + cover_bonus)) * 5
  if hit_chance < 5:
    hit_chance = 5
  elif hit_chance > 95:
    hit_chance = 95
  hit_chance = hit_chance * (1.0 - miss_chance)
  return hit_chance


def display_chance(hit_chance, name, target):
  '''
  Prints the character's chance to hit their target
  :param hit_chance: Chance to hit target, float
  :param name: Character's name, string
  :return: none
  '''
  print(f"\n{name} has a {hit_chance}% chance to hit {target}!\n")
  time.sleep(1.5)


def goodbye(character_count):
  '''
  Prints exit message
  :param character_count: total number of names entered this session, int
  :return: none
  '''
  #The condition accounts for plural/singular grammar.
  if character_count == 1: 
    print(f"\nYou entered {character_count} character this session. "
          + "Good luck, and may you roll high!")
  else:
    print(f"\nYou entered {character_count} characters this session. "
          + "Good luck, and may you roll high!")
  time.sleep(3)


def get_confirm(prompt):
  '''
  Gets the specific string "y" or "n" from the user, used for confirmation
  prompts in other function.
  :param prompt: the prompt to use for the input function, string
  :return: confirm, string
  '''
  confirm = input(prompt)
  confirm = confirm.lower()
  while confirm != 'n' and confirm != 'y':
    print("Please enter 'y' or 'n' (without quotes)")
    confirm = input(prompt)
    confirm = confirm.lower()
  return confirm


def display_saves(names, attack_bonus, char_index, targets, armor_class, 
                  target_index):
  '''
  Prints the saved parallel list data for characters and targets, and the 
  menu choices for the saves submenu.
  :param names: All character names, list
  :param attack_bonus: Matching character attack bonuses, list
  :param targets: All target names, list
  :param attack_bonus: Matching target armor classes, list
  :param char_index: the current character/bonus index, int
  :param target_index: the current target/armor class index, int
  :return: none
  '''
  i = 0
  print("\n\n     Characters\t       |\tTargets")
  print("Name\t\tBonus  | Targets\tAC")
  print(("-" * 14) + "  " + ("-" * 6) + " | " + ("-" * 13) + "  " + ("-" * 4))
  while i < len(names) or i < len(targets):
    if i < len(names):
      if i == char_index:
        print(">", end = '')
      else:
        print(" ", end = '')
      print(f"{names[i]:<13.13}  {attack_bonus[i]:<+7}", end = "| ")
    else:
      print("\t\t       ", end = "| ")
    if i < len(targets):
      if i == target_index:
        print(">", end = '')
      else:
        print(" ", end = '')
      print(f"{targets[i]:<13.13}  {armor_class[i]:}")
    else:
      print()
    i += 1
  
  print("\n1) Load character")
  print("2) Load target")
  print("3) Calculate from saves, without cover/concealment")
  print("4) Back")


def load(names, prompt_type):
  '''
  User inputs a character or target name, which is checked against the 
  passed list to return the matching index.
  :param names: list of characters/targets, list
  :param prompt_type: Specifies in prompt what data is being asked for, string
  :return: character list index
  '''
  name = input(f"Which {prompt_type} would you like to load?: ")
  i = 0
  valid = False
  char_index = 0
  while not valid:
    while i < len(names):
      if name.lower() == names[i].lower():
        char_index = i
        valid = True
      i += 1
    if not valid:
      print(f"{prompt_type} not found. Please enter a different " 
            + f"{prompt_type}.")
      name = input(f"Which {prompt_type} would you like to load?: ")
      i = 0
  return char_index  
  


  

main()

