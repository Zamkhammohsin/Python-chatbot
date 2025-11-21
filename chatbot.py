name = input("Hello! what is your name? ")
print(f"Nice to meet you, {name}!")

age_input = input("How old are you? ")
age = int(age_input)
bot_age = 3
age_difference = age - bot_age
print(f"You are {age_difference} years older than me. I'm only {bot_age} years old!")

color_input = input("what's your favorite color? ")
color = color_input
print(f"oh, {color} is a beautiful color!")

place_input = input("Where do you live? ")
place = place_input
print(f"nice, so you're {name} and you're {age_input} years old, your favorite color is {color_input} and you live in {place_input}")

response_input = input("Wanna play a guessing game with me?(yes or no) ")
response = response_input
if response == "yes":
    answer_input = input("What is the capital of pakistan? ")
    answer = answer_input
if response != "yes":
    print("Nevermind it would had been fun though")    
if answer == "islamabad":
    print("Correct! islamabad is the capital of pakistan")
else:
    print("Wrong! :(")
    Answer_input = input("Wanna know the answer? ")
    Answer = Answer_input
    if Answer == "yes":
        print("Correct answer is...Islamabad!")
    else:
        print("Your loss human")
        