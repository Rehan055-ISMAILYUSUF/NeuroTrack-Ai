from database.db import create_database
from database.db import save_log

from database.auth import signup
from database.auth import login

from ai.ai_coach import generate_feedback
from ai.daily_challenge import get_challenge
from ai.focus_age import get_focus_age
from ai.future_self import predict_future
from ai.producticity_animal import get_animal

create_database()

print("===== NEUROTRACK AI =====")

print("1. SIGNUP")
print("2. LOGIN")

choice = input("Enter your choice (1 or 2): ")

if choice == "1":

    username = input("Create Username: ")
    password = input("Create Password: ")

    if signup(username, password):
        print("Account Created Successfully!")
        print("Run the program again and login.")
    else:
        print("Username Already Exists!")

    exit()

elif choice == "2":

    username = input("Username: ")
    password = input("Password: ")

    user = login(username, password)

    if user:
        print("Login Successful!")
    else:
        print("Invalid Credentials!")
        exit()

else:
    print("Invalid Choice!")
    exit()

# User Data Input

name = input("Enter Name: ")
age = int(input("Enter Age: "))
study = float(input("Study Hours: "))
scroll = float(input("Scroll Hours: "))
sleep = float(input("Sleep Hours: "))
exercise = float(input("Exercise Hours: "))
mood = input("Mood: ")

# Focus Score

focus_score = 50

focus_score += study * 10
focus_score += sleep * 3
focus_score += exercise * 5
focus_score -= scroll * 8

if focus_score > 100:
    focus_score = 100

if focus_score < 0:
    focus_score = 0

save_log(
    name,
    age,
    study,
    scroll,
    sleep,
    exercise,
    mood,
    round(focus_score)
)

animal = get_animal(study, scroll, sleep)

focus_age = get_focus_age(age, focus_score)

future_level, success_chance = predict_future(focus_score)

feedback = generate_feedback(
    study,
    scroll,
    sleep
)

challenge = get_challenge()

print("\n===== AI REPORT =====")

print("Focus Score:", round(focus_score))
print("Productivity Animal:", animal)
print("Focus Age:", focus_age)

print("Future Prediction:", future_level)
print("Success Chance:", success_chance)

print("\nAI Coach:")
print(feedback)

print("\nToday's Challenge:")
print(challenge)

print("\nData Saved Successfully!")