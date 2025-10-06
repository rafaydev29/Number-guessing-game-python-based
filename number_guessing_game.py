import random
secret_number=random.randint(1,8)

print("hello welcome to number guessing games")
print("start guessing") 

while True:
    guess = int(input("enter your guessed number : "))
    if guess > secret_number:
        print("☹️ ☹️ ☹️ to big keep guessing")
    elif guess < secret_number:
        print("☹️ ☹️ ☹️ to small keep guessing")
    elif guess == secret_number:
        print("🎉 🎉 🎉 congratulation you have guess the correct number")
        break
    else:
        print("error")
        break

