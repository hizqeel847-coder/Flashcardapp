flashcards = {}

def add_card():
    question = input("Enter question: ")
    answer = input("Enter answer: ")
    flashcards[question] = answer

def quiz_mode():
    score = 0
    for question, answer in flashcards.items():
        user_answer = input(question + ": ")
        if user_answer.lower() == answer.lower():
            print("Correct!")
            score += 1
        else:
            print(f"Sorry, the correct answer is {answer}.")
    print(f"Your final score is {score} out of {len(flashcards)}")

while True:
    print("1. Add Card")
    print("2. Quiz Mode")
    print("3. Exit")
    choice = input("Choose an option: ")
    if choice == "1":
        add_card()
    elif choice == "2":
        quiz_mode()
    elif choice == "3":
        break
    else:
        print("Invalid option. Please choose again.") 