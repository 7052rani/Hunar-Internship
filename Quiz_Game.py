print("********************************************")
print("\t Welcome To My Quiz Game !!!!")
print("*********************************************")

question_bank = [
    {"text": "1. Which of the following is the correct syntax to print something in C?", "Answer": "B"},
    {"text": "2. C language was developed by whom?", "Answer": "C"},
    {"text": "3. Which header file is needed for printf()?", "Answer": "B"},
    {"text": "4. Which operator is used to get the remainder?", "Answer": "C"},
    {"text": "5. Which of the following is a valid variable name?", "Answer": "B"},
    {"text": "6. Which of the following is NOT a data type?", "Answer": "B"},
    {"text": "7. Which keyword is used to stop a loop?", "Answer": "C"},
    {"text": "8. What is the default return type of main() in C (old versions)?", "Answer": "B"},
    {"text": "9. Which operator is used to assign a value?", "Answer": "B"},
    {"text": "10. What does sizeof(int) return?", "Answer": "A"},
]
Options = [
    ["A. echo('Hello');","B. printf('Hello');", "C. print('Hello');","D. cout << 'Hello';"],
    ["A. James Gosling","B. Bjarne Stroustrup", "C. Dennis Ritchie","D. Guido van Rossum"],
    ["A. stdlib.h","B. stdio.h", "C. math.h","D. string.h"],
    ["A. /","B. *", "C. %","D. //"],
    ["A. 1value","B. value1", "C. value-1","D. @value"],
    ["A. int","B. real", "C. char","D. double"],
    ["A. end","B. stop", "C. break","D. exit"],
    ["A. void","B. int", "C. char","D. float"],
    ["A. ==","B. =", "C. :=","D. !="],
    ["A. clean()","B. clrscr()", "C. reset()","D. clear()"],
]
score = 0
def check_answer(user_guess, correct_answer):
    return user_guess == correct_answer
for question_num in range(len(question_bank)):
    print("\n" + question_bank[question_num]["text"])
    for opt in Options[question_num]:
        print(opt)

    guess = input("Enter Your Answer (A/B/C/D): ").upper()
    correct = question_bank[question_num]["Answer"]
    is_correct = check_answer(guess, correct)
    if is_correct:
        print("Correct Answer! 😊")
        score += 1
    else:
        print("Incorrect Answer!😔")
        print("Correct answer:", correct)

# FINAL SCORE
print("\n********************************************")
print("\t YOUR  QUIZ COMPLETED")
print("********************************************")

print(f"You answered {score} out of {len(question_bank)} questions correctly.")
percentage = (score / len(question_bank)) * 100
print(f"Your Score Percentage is: {percentage}%")
print("********************************************")
