import math
import random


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

# Intialise game variables
mode = "regular"
rounds_played = 0


print("📊📊📊 Math Quiz! 📊📊📊")
print()

# Instructions

want_instructions = string_checker("[?] Do you want to start the quiz: ")
if want_instructions == "yes":


    # ask user if they want to customise the number range
    default_params = string_checker("[?] Do you want to use default settings: ")
    if default_params == "yes":
        low_num = 1
        high_num = 20

        # allow user to choose the high / low number
    else:
        low_num = int(input("Range 1?: "))
        high_num = int(input("Range 2?: "))

    # Ask user for number of rounds / infinite mode
    num_rounds = int_check("How many questions would you like? Push <enter> for infinite mode: ")

    if num_rounds == "infinite":
        mode = "infinite"
        num_rounds = 5

    # Game loop starts here
    while rounds_played < num_rounds:

        # Rounds headings (based on mode)
        if mode == "infinite":
            rounds_heading = f"\n Question {rounds_played + 1} (Infinite Mode) "
        else:
            rounds_heading = f"\n Question {rounds_played + 1} of {num_rounds} "

        print(rounds_heading)
        print()

        # get user choice
        user_choice = input("Choose: ")

        # If user choice is the exit code, break the loop
        if user_choice == "xxx":
            break

        rounds_played += 1


        # if users are in infinite mode, increase number of rounds!
        if mode == "infinite":
            num_rounds += 1


    # Game loop ends here

    # Game History / Statistics area


