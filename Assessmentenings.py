import math, random


# checks users enter yes (y) or no (n)
def string_checker(question, valid_ans=("yes", "no")):

    error = f"Please enter a valid option from the following list: {valid_ans}"

    while True:

        # Get user response and make sure it's lowercase
        user_response = input(question).lower()

        for item in valid_ans:
            # check if the user response is a word in the list
            if item == user_response:
                return item

            # check if the user response is the same as
            # the first letter of an item in the list
            elif user_response == item[0]:
                return item

        # print error if user does not enter something that is valid
        print(error)
        print()


def instruction():
    print('''

*** Instructions ****

To begin, choose the number of questions for the quiz and customize
your range or use the default numbers (1,20).

The quiz will test you in 4 different operations addition (+), 
subtraction (-), multiplication (*), division (/).

Your goal is to try to pass the test and get a grade above 50%

Good luck.

    ''')


def int_check(question, low=None, high=None, exit_code=None):
    # if any integer is allowed...
    if low is None and high is None:
        error = "Please enter an integer"

    # if the number needs to be more than an
    # integer (ie: rounds / "high number")
    elif low is not None and high is None:
        error = (f"Please enter an integer that is"
                 f" more than / equal to {low}")

    # if the number needs to between low & high
    else:
        error = (f"Please"
                 f" enter an integer that"
                 f" is between {low} and {high} (inclusive)")

    while True:
        response = input(question).lower()

        # check for infinite mode / exit code
        if response == exit_code:
            return response

        try:
            response = int(response)

            # check response is not too low...
            if low is not None and response < low:
                print(error)

            # check response is more than the low number
            elif high is not None and response > high:
                print(error)

            # if response is valid, return it
            else:
                return response

        except ValueError:
            print(error)


# Main Routine Starts here

quiz_history = []
# Intialise game variables
num_questions = 0
rounds_fail = 0

print("📊📊📊 Math Quiz! 📊📊📊")

# Instructions

want_instructions = string_checker("[?] Do you want to start the quiz: ")
if want_instructions == "yes":

    want_instructions = string_checker("[?] Do you want to read the instructions: ")

    # checks users enter yes (y) or no (n)
    if want_instructions == "yes":
        instruction()

    # ask user if they want to customise the number range
    default_params = string_checker("[?] Do you want to use default numbers: ")
    if default_params == "yes":
        low_num = 1
        high_num = 20

        # allow user to choose the high / low number
    else:
        low_num = int(input("Range 1?: "))
        high_num = int(input("Range 2?: "))

    # Ask user for number of rounds
    num_rounds = int_check("[?] How many questions would you like: ")

    # Rounds headings
    rounds_heading = f"\n Question {num_questions + 1} of {num_rounds}"

    # Test loop starts here

    for item in range(num_rounds):
        # Generate two random numbers within the input range
        num1 = random.randint(low_num, high_num)
        num2 = random.randint(low_num, high_num)
        num3 = (num1 * num2)

        question = random.choice(['+', '-', '*', '/'])

        # Generate question
        if question == '+':
            answer = num1 + num2
        elif question == '-':
            answer = num1 - num2
        elif question == '*':
            answer = num1 * num2
        if question == '/':
            answer = num3 / num2
            question = f"{num3} {question} {num2}"
        else:
            question = f"{num1} {question} {num2}"

        user_answer = int(input(f"Question {item + 1}: {question} = "))

        if user_answer == answer:
            print("Nice one you got it right!")
            history_item = f"""
            
   Question {item + 1 } of {num_rounds}
    You said {user_answer} which is right! 
           """
            quiz_history.append(history_item)

        else:
           print(f"Oops you got it wrong. The answer is {answer}")
           rounds_fail += 1
           history_item = f"""
        
   Question {item + 1} of {num_rounds}
    You said {user_answer} which is wrong. 
    
         {question} = {answer}
          """
        quiz_history.append(history_item)

# Test loop ends here

# Test Results / Statistics Area

rounds_pass = num_rounds - rounds_fail
percent_passed = (rounds_pass / num_rounds) * 100
percent_failed = (rounds_fail / num_rounds) * 100
percent_tied = 100 - percent_passed - rounds_fail

print("📄📄📄 Test Results 📄📄📄")
print(f" Pass: {percent_passed:.2f} | Failed: {percent_failed:.2f}")

# Display test results on request
see_history = string_checker("[?] Do you want to see your Test Results: ")
if see_history == "yes":
    for item in quiz_history:
       print(item)





