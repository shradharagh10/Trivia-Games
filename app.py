#Module imported
import time

#Time for the countdown!
for i in range(5,0,-1):
    print(i)
    time.sleep(1)

#This is the introduction - asking the user for their name and greeting them
print("Welcome to Trivia Games!")
name = input("What is your name? ")
print("Hello " + name + "!")

#We come to the premise of the game
category_input = input("Let's first start with a few would you rather questions to pump your blood. Pick your category: Superpowers, Food, Tech, Travel, Pop Culture. Type -1 to stop the trivia. Remember, only one question per category! ")

#Setting up a while loop so that the users can enjoy 5 would you rather puzzles
while category_input.lower()!="-1":

#If loops for each category - the question with a follow-up comment!
    if category_input.lower()=="superpowers":
        superpower = input("Would you rather have super strength or super speed? ")
        print("Me too!")

    elif category_input.lower()=="food":
        food = input("Would you rather have to eat cheese or chocolate for the rest of your life? ")
        print(food + "? I would choose that as well!")

    elif category_input.lower()=="tech":
        tech = input("Would you rather give up streaming services or social media? ")
        print("It's a tough choice, but I would do the same!")

    elif category_input.lower()=="travel":
        travel = input("Would you rather only ever vacation on cold, snowy places, or hot, tropical destinations? ")
        print("Whatever you say! I'd go hot and toasty")

    elif category_input.lower()=="pop culture":
        pop = input("Would you rather live inside a sitcom or a musical? ")
        print("A " + pop + "? I think so too!")

#Once the user is done with the game, this statement will exit the loop and move on!
    elif category_input.lower()=="-1":
        print("All right! Let's move on!")

#To make sure that the user provides a valid input!
    else:
        print("Please type in a valid input")
    
#Repeating the question again and reminding the user of the categories they can choose from
    category_input = input("Pick another category - Superpowers, Food, Tech, Travel, Pop Culture - or -1 to quit: ")

print("All right! Let's move on to our second and final stage of the game - Jeopardy!")

#Time for some Jeopardy, folks!
ready = input("Now, I know you'll be absolutely thrilled and SO ready, but just to check - are you ready? Type yes/no! ")

#My wonderful comments based on the user's choice
if ready.lower() == "yes":
    print("I knew you had it in you. Let's do this!")
else:
    print("It's all good. Thank you for playing! Have a good one!")
    exit()

#Setting up our Jeopardy game
jeopardy_category_input = input("Pick your Jeopardy category: Disney Characters, Movies, US Presidents, Music, Food. Type -1 to stop the trivia. Remember, only one question per category! By the way, I choose the money amounts, and if you get a question wrong, no penalties! ")
score = 0

#Setting up a while loop so that the users can enjoy 5 Jeopardy puzzles
while jeopardy_category_input.lower()!="-1":

#If loops for each category - the question with a follow-up comment!
    if jeopardy_category_input.lower()=="disney characters":
        print("You're in luck! It's an easy $100 question")
        frozen = input("This snowman loves warm hugs. Who is ____ ? Type only the character's name ")
        if frozen.lower() == "olaf":
            print("Yay! You got it right!")
            score += 100
        else:
            print("Good try! The answer was Olaf from Frozen")

    elif jeopardy_category_input.lower()=="movies":
        inception = input("$300 - In this 2010 sci-fi thriller, thief Dom Cobb enters people's dreams to plant an idea inside a CEO's mind. What is _____? Type only the movie's name ")
        if inception.lower() == "inception":
            print("Great job!")
            score += 300
        else:
            print("Good try! The answer was Inception, directed by Christopher Nolan")

    elif jeopardy_category_input.lower()=="us presidents":
        print("A tough one right here! It's a whopping $500 question!")
        president = input("Besides Donald Trump, this Democrat is the only other person to serve 2 non-consecutive terms in office. Who is ____ ? Type the first and last name of the president ")
        if president.lower() == "grover cleveland":
            print("Wow! Nice job!")
            score += 500
        else:
            print("Good try! The answer was Grover Cleveland. He served as the 22nd and 24th president")

    elif jeopardy_category_input.lower()=="music":
        music = input("$400 - Before launching her massive solo career, Beyoncé rose to fame in the late 1990s as the lead singer of this R&B girl group. What is _____? Type only the band's name ")
        if music.lower() == "destiny's child":
            print("Awesome!")
            score += 400
        else:
            print("Good try! The answer was Destiny's Child.")

    elif jeopardy_category_input.lower()=="food":
        food = input("$200 - This creamy green dip, traditionally made with mashed avocados, lime juice, cilantro, and salt, originated in Mexico. What is _____? Type only the food's name ")
        if food.lower() == "guacamole" or food.lower()=="guac":
            print("Nicely done!")
            score += 200
        else:
            print("Good try! The answer was guacamole, the delicious dip of all time, en mi opinión.")

#To make sure that the user provides a valid input!
    else:
        print("Please type in a valid input")
    
#Repeating the question again and reminding the user of the categories they can choose from
    jeopardy_category_input = input("Pick another category - Disney Characters, Movies, US Presidents, Music, Food - or -1 to quit: ")

#Once the user is done with the game, this statement will exit the loop and end the program!
print(f"Congratulations! Your score is: {score}. Thanks for playing!")
exit()