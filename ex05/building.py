import sys


def get_chars_count(txt: str) -> dict:
    """Calculate the count of characters present in text.

    Args:
        txt (str): the text to process

    Returns:
        dict with the keys: uppercase, lowercase, punctuation, space, digit
    """
    upp = 0
    low = 0
    pun = 0
    space = 0
    dig = 0
    for char in txt:
        if char.isupper():
            upp += 1
        elif char.islower():
            low += 1
        elif char.isspace():
            space += 1
        elif char.isdigit():
            dig += 1
        elif is_punc(char):
            pun += 1
    return {
        "uppercase": upp,
        "lowercase": low,
        "punctuation": pun,
        "space": space,
        "digit": dig
    }


def is_punc(c: str) -> bool:
    """Check if a character is a standard punctuation symbol.

    Args:
        c (str): The single character to check.

    Returns:
        bool: True if the character is in the punctuation set, False otherwise.
    """
    pun_set = "!\"#$%&'()*+,-./:;<=>?@[\\]^_`{|}~"
    return c in pun_set


def main():
    """Parse command line arguments or user input
        to count and display character types.

    This function serves as the entry point
    for the autonomous program that analyzes text.
    It accepts a single text argument via the command line.
    If no argument is provided, it falls
    back to interactive console input.
    If too many arguments are provided, it terminates
    with an error.

    Raises:
        AssertionError: If more than one command line
            argument is passed to the script.
        SystemExit: Terminate with status code 1
            upon catching an AssertionError.
    """
    try:
        if len(sys.argv) > 2:
            raise AssertionError("more than one argument is provided")
        if len(sys.argv) < 2:
            print("What is the text to count?")
            txt = sys.stdin.readline()
        else:
            txt = sys.argv[1]
        count = get_chars_count(txt)
        print(f"The text contains {len(txt)} characters:")
        print(f"{count['uppercase']} upper letters")
        print(f"{count['lowercase']} lower letters")
        print(f"{count['punctuation']} punctuation marks")
        print(f"{count['space']} spaces")
        print(f"{count['digit']} digits")
    except AssertionError as error:
        print(f"AssertionError: {error}", file=sys.stderr)
        sys.exit(1)
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
