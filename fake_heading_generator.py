# 1) Import the random module
import random
#2) Create Sunjects 
subjects = [
  "Sharukh khan",
  "Nirmala  Sitharaman",
  "Kapil sharma ",
  "A Mumbai Dog",
  " Atharva Ugale",
  "Prime Minister Modi",
  "Auto Rickshaw driverr from Chhatrapati Sambhajinagar"
]

action = [
  "Launches",
  "Cancels",
  "Jumps",
  "clashes",
  "Eats",
  "Declares war on",
  "Orders"
]

places_or_things = [
  "at Red fort",
  "in Mumbai Central Jail",
  "Happy Park",
  "For the laughing club",
  "Never Seen at Chhatrapati Sambhajinagar"
]

#3) Starting the headline generation loop
while True:
  subjects = random.choice(subjects)
  action = random.choice(action)
  places_or_things = random.choice(places_or_things)

  headline = f" BREAKING NEWS: {subjects} {action} {places_or_things}"
  print("\n" + headline)

  user_input = input("\nDo You want another Funny Headline? (yes/No)").strip()
  if user_input == "no":
    break

  #print the goodbye
  
  print("\nHave a fun day with the funny headline generator Bye!")