import random
import string
import sys

# ANSI Color Codes
class Colors:
    HEADER = '\033[95m'
    OKBLUE = '\033[94m'
    OKCYAN = '\033[96m'
    OKGREEN = '\033[92m'
    WARNING = '\033[93m'
    FAIL = '\033[91m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'

def generate_password(length, use_upper, use_digits, use_special):
    characters = string.ascii_lowercase
    if use_upper:
        characters += string.ascii_uppercase
    if use_digits:
        characters += string.digits
    if use_special:
        characters += string.punctuation
    
    if not characters:
        return None
    
    password = ''.join(random.choice(characters) for _ in range(length))
    return password

def show_header():
    print(f"\n{Colors.HEADER}{Colors.BOLD}==================================={Colors.ENDC}")
    print(f"{Colors.HEADER}{Colors.BOLD}     PREMIUM PASSWORD GENERATOR    {Colors.ENDC}")
    print(f"{Colors.HEADER}{Colors.BOLD}==================================={Colors.ENDC}")

def get_input_bool(prompt):
    while True:
        choice = input(f"{prompt} (y/n): ").strip().lower()
        if choice in ['y', 'yes']: return True
        if choice in ['n', 'no']: return False
        print(f"{Colors.FAIL}Please enter 'y' or 'n'.{Colors.ENDC}")

def main():
    while True:
        show_header()
        
        try:
            length = int(input(f"{Colors.BOLD}Enter desired password length: {Colors.ENDC}"))
            if length <= 0:
                print(f"{Colors.FAIL}Length must be greater than 0.{Colors.ENDC}")
                continue
        except ValueError:
            print(f"{Colors.FAIL}Please enter a valid number for length.{Colors.ENDC}")
            continue

        print(f"\n{Colors.OKCYAN}Customize Complexity:{Colors.ENDC}")
        use_upper = get_input_bool("Include Uppercase letters?")
        use_digits = get_input_bool("Include Numbers?")
        use_special = get_input_bool("Include Special characters?")

        password = generate_password(length, use_upper, use_digits, use_special)
        
        if password:
            print(f"\n{Colors.OKGREEN}{Colors.BOLD}GENERATED PASSWORD:{Colors.ENDC}")
            print(f"{Colors.BOLD}{Colors.OKBLUE}{password}{Colors.ENDC}")
        else:
            print(f"{Colors.FAIL}Error: No character types selected.{Colors.ENDC}")

        if not get_input_bool("\nGenerate another password?"):
            print(f"{Colors.OKBLUE}Stay secure! Goodbye.{Colors.ENDC}")
            break

if __name__ == "__main__":
    main()
