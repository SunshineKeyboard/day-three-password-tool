import string
import secrets


def generate_password(length=12, use_lower=True, use_upper=True, use_digits=True, use_symbols=True):
    """Generate a random password based on the chosen options."""
    characters = ""

    if use_lower:
        characters += string.ascii_lowercase
    if use_upper:
        characters += string.ascii_uppercase
    if use_digits:
        characters += string.digits
    if use_symbols:
        characters += string.punctuation

    if not characters:
        print("You must select at least one character type.")
        return None

    # Use secrets for cryptographically strong randomness
    password = "".join(secrets.choice(characters) for _ in range(length))
    return password


def check_strength(password):
    """Return a simple strength rating: 'weak', 'medium', or 'strong'."""
    length_score = len(password)

    has_lower = any(c.islower() for c in password)
    has_upper = any(c.isupper() for c in password)
    has_digit = any(c.isdigit() for c in password)
    has_symbol = any(c in string.punctuation for c in password)

    variety_score = sum([has_lower, has_upper, has_digit, has_symbol])

    # Simple scoring rules
    if length_score >= 12 and variety_score >= 3:
        return "strong"
    elif length_score >= 8 and variety_score >= 2:
        return "medium"
        # length/variety lower than this is "weak"
    else:
        return "weak"


def main():
    while True:
        print("\n=== Password Tool ===")
        print("1) Generate a password")
        print("2) Check password strength")
        print("3) Quit")

        choice = input("Choose an option (1-3): ").strip()

        if choice == "1":
            try:
                length = int(input("Enter desired length (e.g., 12): ").strip())
            except ValueError:
                print("Please enter a valid number for length.")
                continue

            if length < 4:
                print("Password length should be at least 4.")
                continue

            use_lower = input("Include lowercase letters? (y/n): ").strip().lower() == "y"
            use_upper = input("Include uppercase letters? (y/n): ").strip().lower() == "y"
            use_digits = input("Include digits? (y/n): ").strip().lower() == "y"
            use_symbols = input("Include symbols? (y/n): ").strip().lower() == "y"

            password = generate_password(
                length=length,
                use_lower=use_lower,
                use_upper=use_upper,
                use_digits=use_digits,
                use_symbols=use_symbols,
            )

            if password:
                rating = check_strength(password)
                print(f"\nGenerated password: {password}")

                if rating == "weak":
                    print("Strength: weak — consider adding more length or character variety.")
                elif rating == "medium":
                    print("Strength: medium — decent, but could be stronger.")
                else:
                    print("Strength: strong — great job!")

        elif choice == "2":
            pwd = input("Enter a password to check: ")
            rating = check_strength(pwd)

            if rating == "weak":
                print("Password strength: weak — consider adding more length or character variety.")
            elif rating == "medium":
                print("Password strength: medium — decent, but could be stronger.")
            else:
                print("Password strength: strong — great job!")

        elif choice == "3":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Please enter 1, 2, or 3.")


if __name__ == "__main__":
    main()
