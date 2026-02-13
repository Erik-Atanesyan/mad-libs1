import random
colors = ["red", "blue", "green", "yellow", "purple", "pink"]
numbers = [str(i) for i in range(0, 101)]  
measures_of_time = ["minutes", "hours", "days", "weeks"]
silly_words = ["blop", "flibber", "wobble", "gloop", "zing"]

def hospital_story():
    number = random.choice(numbers)
    measure_of_time = random.choice(measures_of_time)
    transport = input("Enter a mode of transportation: ")
    adjective1 = input("Enter an adjective: ")
    adjective2 = input("Enter another adjective: ")
    noun1 = input("Enter a noun: ")
    color = random.choice(colors)
    body_part1 = input("Enter a part of the body: ")
    verb1 = input("Enter a verb: ")
    number2 = random.choice(numbers)
    noun2 = input("Enter another noun: ")
    noun3 = input("Enter another noun: ")
    body_part2 = input("Enter another part of the body: ")
    verb2 = input("Enter another verb: ")
    noun4 = input("Enter another noun: ")
    adjective3 = input("Enter another adjective: ")
    silly_word = random.choice(silly_words)
    noun5 = input("Enter another noun: ")

    story = f"""It was about {number} {measure_of_time} ago when I arrived at the hospital in a {transport}.
The hospital is a/an {adjective1} place, there are a lot of {adjective2} {noun1} here.
There are nurses here who have {color} {body_part1}.
If someone wants to come into my room I told them that they have to {verb1} first.
I’ve decorated my room with {number2} {noun2}.
Today I talked to a doctor and they were wearing a {noun3} on their {body_part2}.
I heard that all doctors {verb2} {noun4} every day for breakfast.
The most {adjective3} thing about being in the hospital is the {silly_word} {noun5}!"""
    print(story)

def camping_story():
    proper_noun = input("Enter a person's name: ")
    noun1 = input("Enter a noun: ")
    adjective1 = input("Enter an adjective (feeling): ")
    verb1 = input("Enter a verb: ")
    adjective2 = input("Enter another adjective (feeling): ")
    animal1 = input("Enter an animal: ")
    verb2 = input("Enter another verb: ")
    color = random.choice(colors)
    verb_ing = input("Enter a verb ending in 'ing': ")
    number = random.choice(numbers)
    measure_of_time = random.choice(measures_of_time)
    color2 = random.choice(colors)
    animal2 = input("Enter another animal: ")
    number2 = random.choice(numbers)
    silly_word = random.choice(silly_words)
    noun2 = input("Enter another noun: ")

    story = f"""
This weekend I am going camping with {proper_noun}.
I packed my lantern, sleeping bag, and {noun1}.
I am so {adjective1} to {verb1} in a tent.
I am {adjective2} we might see a(n) {animal1}, I hear they’re kind of dangerous.
While we’re camping, we are going to hike, fish, and {verb2}.
I have heard that the {color} lake is great for {verb_ing}.
Then we will {verb_ing} hike through the forest for {number} {measure_of_time}.
If I see a {color2} {animal2} while hiking, I am going to bring it home as a pet!
At night we will tell {number2} {silly_word} stories and roast {noun2} around the campfire!!
"""
    print(story)

def castle_story():
    proper_noun = input("Enter a person's name: ")
    adjective1 = input("Enter an adjective: ")
    color = random.choice(colors)
    animal1 = input("Enter an animal: ")
    place = input("Enter a place: ")
    adjective2 = input("Enter another adjective: ")
    magical_creature1 = input("Enter a magical creature (plural): ")
    adjective3 = input("Enter another adjective: ")
    magical_creature2 = input("Enter another magical creature (plural): ")
    room = input("Enter a room in a house: ")
    noun1 = input("Enter a noun: ")
    noun2 = input("Enter another noun: ")
    noun3 = input("Enter another noun (plural): ")
    adjective4 = input("Enter another adjective: ")
    noun4 = input("Enter another noun (plural): ")
    number = random.choice(numbers)
    measure_of_time = random.choice(measures_of_time)
    verb_ing = input("Enter a verb ending in 'ing': ")
    adjective5 = input("Enter another adjective: ")
    noun5 = input("Enter another noun: ")

    story = f"""
Dear {proper_noun}, I am writing to you from a {adjective1} castle in an enchanted forest.
I found myself here one day after going for a ride on a {color} {animal1} in {place}.
There are {adjective2} {magical_creature1} and {adjective3} {magical_creature2} here!
In the {room} there is a pool full of {noun1}.
I fall asleep each night on a {noun2} of {noun3} and dream of {adjective4} {noun4}.
It feels as though I have lived here for {number} {measure_of_time}.
I hope one day you can visit, although the only way to get here now is {verb_ing} on a {adjective5} {noun5}!!
"""
    print(story)
print("\nChoose a story template:")
print("1 - Hospital Story")
print("2 - Camping Story")
print("3 - Castle Story")
ch = input("Your choice: ").strip().lower()
if ch == "1":
    hospital_story()
elif ch == "2":
    camping_story()
elif ch == "3":
    castle_story()
else:
    print("Error!")
