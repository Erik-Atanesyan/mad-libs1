import random

colors = ["red", "blue", "green", "yellow", "purple", "pink"]
numbers = list(range(0, 101))
measures_of_time = ["minutes", "hours", "days", "weeks"]
silly_words = ["blop", "flibber", "wobble", "gloop", "zing"]

def get_non_empty(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Input cannot be empty. Try again.")

def hospital_story():
    number = random.choice(numbers)
    measure_of_time = random.choice(measures_of_time)
    transport = get_non_empty("Enter a mode of transportation: ")
    adjective1 = get_non_empty("Enter an adjective: ")
    adjective2 = get_non_empty("Enter another adjective: ")
    noun1 = get_non_empty("Enter a noun: ")
    color = random.choice(colors)
    body_part1 = get_non_empty("Enter a part of the body: ")
    verb1 = get_non_empty("Enter a verb: ")
    number2 = random.choice(numbers)
    noun2 = get_non_empty("Enter another noun: ")
    noun3 = get_non_empty("Enter another noun: ")
    body_part2 = get_non_empty("Enter another part of the body: ")
    verb2 = get_non_empty("Enter another verb: ")
    noun4 = get_non_empty("Enter another noun: ")
    adjective3 = get_non_empty("Enter another adjective: ")
    silly_word = random.choice(silly_words)
    noun5 = get_non_empty("Enter another noun: ")

    print("\n--- Your Story ---\n")
    print(f"""It was about {number} {measure_of_time} ago when I arrived at the hospital in a {transport}.
The hospital is a {adjective1} place, there are a lot of {adjective2} {noun1} here.
There are nurses here who have {color} {body_part1}.
If someone wants to come into my room I told them that they have to {verb1} first.
I’ve decorated my room with {number2} {noun2}.
Today I talked to a doctor and they were wearing a {noun3} on their {body_part2}.
I heard that all doctors {verb2} {noun4} every day for breakfast.
The most {adjective3} thing about being in the hospital is the {silly_word} {noun5}!""")

def camping_story():
    proper_noun = get_non_empty("Enter a person's name: ")
    noun1 = get_non_empty("Enter a noun: ")
    adjective1 = get_non_empty("Enter an adjective (feeling): ")
    verb1 = get_non_empty("Enter a verb: ")
    adjective2 = get_non_empty("Enter another adjective (feeling): ")
    animal1 = get_non_empty("Enter an animal: ")
    verb2 = get_non_empty("Enter another verb: ")
    color = random.choice(colors)
    verb_ing = get_non_empty("Enter a verb ending in 'ing': ")
    number = random.choice(numbers)
    measure_of_time = random.choice(measures_of_time)
    color2 = random.choice(colors)
    animal2 = get_non_empty("Enter another animal: ")
    number2 = random.choice(numbers)
    silly_word = random.choice(silly_words)
    noun2 = get_non_empty("Enter another noun: ")

    print("\n--- Your Story ---\n")
    print(f"""This weekend I am going camping with {proper_noun}.
I packed my lantern, sleeping bag, and {noun1}.
I am so {adjective1} to {verb1} in a tent.
I am {adjective2} we might see a {animal1}, I hear they’re kind of dangerous.
While we’re camping, we are going to hike, fish, and {verb2}.
I have heard that the {color} lake is great for {verb_ing}.
Then we will hike through the forest for {number} {measure_of_time}.
If I see a {color2} {animal2} while hiking, I am going to bring it home as a pet!
At night we will tell {number2} {silly_word} stories and roast {noun2} around the campfire!!""")

def castle_story():
    proper_noun = get_non_empty("Enter a person's name: ")
    adjective1 = get_non_empty("Enter an adjective: ")
    color = random.choice(colors)
    animal1 = get_non_empty("Enter an animal: ")
    place = get_non_empty("Enter a place: ")
    adjective2 = get_non_empty("Enter another adjective: ")
    magical_creature1 = get_non_empty("Enter a magical creature (plural): ")
    adjective3 = get_non_empty("Enter another adjective: ")
    magical_creature2 = get_non_empty("Enter another magical creature (plural): ")
    room = get_non_empty("Enter a room in a house: ")
    noun1 = get_non_empty("Enter a noun: ")
    noun2 = get_non_empty("Enter another noun: ")
    noun3 = get_non_empty("Enter another noun (plural): ")
    adjective4 = get_non_empty("Enter another adjective: ")
    noun4 = get_non_empty("Enter another noun (plural): ")
    number = random.choice(numbers)
    measure_of_time = random.choice(measures_of_time)
    verb_ing = get_non_empty("Enter a verb ending in 'ing': ")
    adjective5 = get_non_empty("Enter another adjective: ")
    noun5 = get_non_empty("Enter another noun: ")

    print("\n--- Your Story ---\n")
    print(f"""Dear {proper_noun}, I am writing to you from a {adjective1} castle in an enchanted forest.
I found myself here one day after going for a ride on a {color} {animal1} in {place}.
There are {adjective2} {magical_creature1} and {adjective3} {magical_creature2} here!
In the {room} there is a pool full of {noun1}.
I fall asleep each night on a {noun2} of {noun3} and dream of {adjective4} {noun4}.
It feels as though I have lived here for {number} {measure_of_time}.
I hope one day you can visit, although the only way to get here now is {verb_ing} on a {adjective5} {noun5}!!""")
def main():
    while True:
        print("\nChoose a story template:")
        print("1 - Hospital Story")
        print("2 - Camping Story")
        print("3 - Castle Story")
        print("4 - Exit")

        choice = input("Your choice: ").strip()

        if choice == "1":
            hospital_story()
        elif choice == "2":
            camping_story()
        elif choice == "3":
            castle_story()
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1–4.")
            continue

        # Replay option
        again = input("\nDo you want to play again? (yes/no): ").strip().lower()
        if again != "yes":
            print("Goodbye!")
            break

if __name__ == "__main__":
    main()
