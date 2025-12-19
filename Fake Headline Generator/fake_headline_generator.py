# Importing the random module
import random

# 2 - Creating Subjects 

subjects = [
    "Shahrukh Khan",
    "Salman Khan", 
    "Aamir Khan", 
    "Ranveer Singh", 
    "Ranveer Kapoor", 
    "Vicky Kaushal", 
    "Hritik Raushan",
    "Ayushmann Khurrana",
    "Sanjay Dutt",
    "Sunny Deol",
    "Rajkumar Rao",
    "Pankaj Tripathi",
    "Leonardo DiCaprio",
    "Brat Pitt",  
    "Tom Cruise", 
    "Chris Evans", 
    "Will Smith", 
    "Adam Driver", 
    "Henry Civill", 
    "Kevin Hart",
    "Dwayne Johnson", 
    "Jason Momoa", 
    "Hugh Jackman", 
    "A Mumbai Cat", 
    "Group of Monkeys", 
    "A Guy With His Bicycle",
    "A Guy", 
    "That Guy", 
    "This Guy", 
    "He", 
    "She", 
    "Crazy Guy", 
    "A Guy Driving His Car", 
    "A Group Of Guys", 
    "A Group Of Girls", 
    "That Girl", 
    "This Girl", 
    "Crazy Girl",
    "Auto Rikshaw Driver From Delhi"
]

actions= [
    "Accidentally Eats",
    "Secretly Steals",
    "Dramatically Forgets", 
    "Panic-Buys", 
    "Argues With", 
    "Challenges To A Dance-off", 
    "Gets Confused By", 
    "Tries To Fix", 
    "Googles How To Escape",
    "Laughs Uncontrollaby By", 
    "Misunderstands", 
    "Declares A War On", 
    "Refuses To Acknowledge", 
    "Celebrates Too Early", 
    "Rage-Quits", 
    "Accidently Leaks", 
    "Gets Roasted By", 
    "Tries To Cancel", 
    "Pretends To Understand", 
    "Claims Credit For", 
    "Overthinks", 
    "Gets Stuck In", 
    "Sends Strongly Worded E-mail About" 
]



places_or_things =[
    "At Red Fort", 
    "In Mumbai's Local Train", 
    "A Plate Of Samosas", 
    "Inside The Parliament", 
    "At Ganga Ghat", 
    "During the IPL Match", 
    "At India Gate"
]

# 3: Start of the headline generation loop 
while True: 
    subject = random.choice(subjects)
    action = random.choice(actions)
    place_or_thing = random.choice(places_or_things)

    headline = f" BREAKING NEWS : {subject} {action} {place_or_thing}"
    print("\n" + headline)


    user_input = input("\nDo You Want Another Headline? (yes/no)").strip().lower()
    if user_input == "no":
        break

# Printing Goodbye Message 
print("\n Thank you For Using The Fake News HEadline Generator. Have A Great Day Ahead")