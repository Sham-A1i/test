"""Module providing a function printing python version."""
import sys

def print_python_version():
    """Function printing pYthon version."""
    print(sys.version)

# 1. Define the 3 quiz questions, multiple-choice options, and correct answers
quiz_data = [
    {
        "question": "What is the correct file extension for Python files?",
        "options": ["A. .pt", "B. .py", "C. .pyt", "D. .python"],
        "answer": "B"
    },
    {
        "question": "Which keyword is used to create a function in Python?",
        "options": ["A. fun", "B. function", "C. def", "D. define"],
        "answer": "C"
    },
    {
        "question": "What is the output of print(2 ** 3) in Python?",
        "options": ["A. 6", "B. 5", "C. 9", "D. 8"],
        "answer": "D"
    }
]

# 2. Initialize the player's score
score = 0

print("=== Welcome to the Python Quiz! ===")
print("Please answer by typing A, B, C, or D.\n")

# 3. Loop through each question in the quiz data
for i, item in enumerate(quiz_data, 1):
    print(f"Question {i}: {item['question']}")

    # Print the multiple-choice options
    for option in item["options"]:
        print(option)

    # Get user input and convert it to uppercase to handle lowercase answers
    user_answer = input("Your answer: ").strip().upper()

    # Check if the answer is correct
    if user_answer == item["answer"]:
        print("✅ Correct!\n")
        score += 1
    else:
        print(f"❌ Incorrect. The correct answer was {item['answer']}.\n")

# 4. Display final results and score
print("=== Quiz Completed ===")
print(f"Your final score is: {score} out of {len(quiz_data)}")

# Calculate and display the score percentage
PERCENTAGE = (score / len(quiz_data)) * 100
print(f"Percentage: {PERCENTAGE:.1f}%")

quit() # End-of-file (EOF)
