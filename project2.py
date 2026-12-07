import random
subjects=["Sharukh Khan", "Virat Kohli", "Nirmala Sitaraman", "A mumbai cat", "A group of monkeys"]
actions=["launches","cancels","dances with", "eats", "declares war on"]
places_or_things=["at Red Fort", "In Mumbai local train", "a plate of samosas", "inside parliament", "at ganga ghat"]
while True:
    subject = random.choice(subjects)
    action = random.choice(actions)
    places_or_thing = random.choice(places_or_things)

    headline=f" BREAKING NEWS: {subject} {action} {places_or_thing}"
    print (headline)

    user_input = input("\nDO you want to generate another headline? (yes/no): ").strip().lower()
    if user_input =="no":
        break

print("Thank you for using the Fake headline generator!")

