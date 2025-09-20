import random as r
import time as t

NUMBER_LENGTH = 4
separator = "-" * 60


def get_random_number() -> list[int]:
    """
    Generates a unique NUMBER_LENGTH-digit number as a list of integers.
    """
    digits = list(range(10))
    numbers = r.sample(digits, NUMBER_LENGTH)
    while numbers[0] == 0:
        numbers = r.sample(digits, NUMBER_LENGTH)
    return numbers


def is_valid(num: str) -> tuple[bool, str]:
    """
    Validates that the input is a NUMBER_LENGTH-digit number that does not start with 0 and does not contain repeated digits.
    """
    # correct number length
    if not num.isdigit() or len(num) != NUMBER_LENGTH:
        return False, f"You have to enter a {NUMBER_LENGTH} digit number."
    # do not start with 0
    if num[0] == "0":
        return False, "The number must not start with 0."
    # do not repeat
    if len(set(num)) != NUMBER_LENGTH:
        return False, "The number must not contain repeated digits."
    return True, ""


def get_user_number() -> list[int]:
    """
    Prompts the user for input and returns it as a list of integers.
    """
    while True:
        user_input = input("Enter a number: ")
        valid, text = is_valid(user_input)
        if valid:
            return list(map(int, str(user_input)))
        else:
            print(f"Invalid input. {text}")


def bulls_cows(
    user_number_list: list[int], random_number_list: list[int]
) -> dict[str, int]:
    """
    Returns a dictionary with counts of bulls and cows.
    """
    bulls = 0
    cows = 0
    for i in range(len(random_number_list)):
        if user_number_list[i] == random_number_list[i]:
            bulls += 1
        elif (
            user_number_list[i] in random_number_list
            and user_number_list[i] != random_number_list[i]
        ):
            cows += 1

    return {"bulls": bulls, "cows": cows}


def game() -> int:
    """
    Runs the game and returns count of guesses as an integer.
    """
    print(f"Hi there!\n{separator}")
    print(
        f"I've generated a random {NUMBER_LENGTH} digit number for you.\nLet's play a bulls and cows game.\n{separator}"
    )
    random_number_list = get_random_number()
    # print(random_number_list)
    user_number_list = get_user_number()
    start_time = t.time()

    guess_count = 0

    while True:
        guess_count += 1

        result = bulls_cows(user_number_list, random_number_list)

        print(
            f"{result['bulls']} {'bull' if result['bulls'] == 1 else 'bulls'}, "
            f"{result['cows']} {'cow' if result['cows'] == 1 else 'cows'}"
        )
        if user_number_list == random_number_list:
            end_time = t.time()
            user_time = end_time - start_time
            congrats = f"Correct, you've guessed the right number in {guess_count} {'guess' if guess_count == 1 else 'guesses'}!\n{separator}\nThat's amazing!"
            print(congrats)
            print(f"Your time: {round(user_time, 2)} seconds")
            return guess_count

        print(separator)
        user_number_list = get_user_number()


if __name__ == "__main__":
    guesses = list()
    while True:
        guess_count = game()
        guesses.append(guess_count)
        play_again = input(
            f"{separator}\nDo you want to play again? If yes enter 1 if no enter 0.: "
        )
        if not int(play_again):
            print(f"Your guesses in this game: {guesses}")
            break
