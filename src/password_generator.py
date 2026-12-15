import random
import string


def generate_password(length):
    """Generate a single strong password of given length."""

    if length < 4:
        raise ValueError(
            "Password length should be at least 4 to include all character types."
        )

    # Available characters
    all_characters = string.ascii_letters + string.digits + string.punctuation

    # Ensure at least one uppercase, lowercase, digit, and special character
    password = [
        random.choice(string.ascii_uppercase),
        random.choice(string.ascii_lowercase),
        random.choice(string.digits),
        random.choice(string.punctuation)
    ]

    # Add remaining random characters
    password += random.choices(
        all_characters,
        k=length - 4
    )

    # Shuffle password characters
    random.shuffle(password)

    return "".join(password)


def generate_passwords(num_passwords, length):
    """Generate multiple passwords."""
    
    return [
        generate_password(length)
        for _ in range(num_passwords)
    ]


def main():

    print("Welcome to the Secure Password Generator!")

    try:
        num_passwords = int(
            input("Enter the number of passwords to generate: ")
        )

        length = int(
            input("Enter the desired length for each password: ")
        )

        if num_passwords < 1:
            raise ValueError(
                "Number of passwords should be at least 1."
            )

        passwords = generate_passwords(
            num_passwords,
            length
        )

        print("\nGenerated Passwords:")

        for index, password in enumerate(passwords, 1):
            print(f"{index}: {password}")


    except ValueError as error:
        print(f"Error: {error}. Please enter valid numbers.")


if __name__ == "__main__":
    main()
