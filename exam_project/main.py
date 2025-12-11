import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def add_numbers(a: float, b: float) -> float:
    """Return the sum of two numbers."""
    return a + b


def reverse_string(s: str) -> str:
    """Return the reverse of the input string."""
    return s[::-1]


def is_valid_email(email: str) -> bool:
    """
    Return True if the email looks valid, False otherwise.
    Simple rule:
    - one "@"
    - at least one "." after "@"
    - no spaces
    """
    if " " in email:
        return False

    if "@" not in email:
        return False

    local, _, domain = email.partition("@")
    if not local or not domain:
        return False

    if "." not in domain:
        return False

    return True


def main() -> None:
    #1. accept two numbers
    logger.info("Enter two numbers to add.")
    first = input("First number: ")
    second = input("Second number: ")

    #convert to float
    try:
        a = float(first)
        b = float(second)
    except ValueError:
        logger.error("You must enter valid numbers.")
        return

    #2. add the two numbers
    total = add_numbers(a, b)
    logger.info(f"The sum of {a} and {b} is {total}")

    #3. reverse a string
    text = input("Enter a string to reverse: ")
    reversed_text = reverse_string(text)
    logger.info(f"Reversed string: {reversed_text}")

    #4. validate an email
    email = input("Enter an email to validate: ")
    if is_valid_email(email):
        logger.info(f"'{email}' looks like a valid email.")
    else:
        logger.info(f"'{email}' is not a valid email.")


if __name__ == "__main__":
    main()
