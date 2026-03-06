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

def add(x, y): return x + y
def subtract(x, y): return x - y
def multiply(x, y): return x * y
def divide(x, y):
    if y == 0:
        raise ValueError("Cannot divide by zero!")
    return x / y

def show_header():
    print(f"\n{Colors.HEADER}{Colors.BOLD}=============================={Colors.ENDC}")
    print(f"{Colors.HEADER}{Colors.BOLD}      MODERN CALCULATOR       {Colors.ENDC}")
    print(f"{Colors.HEADER}{Colors.BOLD}=============================={Colors.ENDC}")

def get_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print(f"{Colors.FAIL}Error: Please enter a valid numeric value.{Colors.ENDC}")

def main():
    while True:
        show_header()
        print(f"{Colors.OKCYAN}Choose an operation:{Colors.ENDC}")
        print("1. Addition (+)")
        print("2. Subtraction (-)")
        print("3. Multiplication (*)")
        print("4. Division (/)")
        print("5. Exit")
        
        choice = input(f"\n{Colors.BOLD}Enter choice (1-5): {Colors.ENDC}").strip()
        
        if choice == '5':
            print(f"{Colors.OKBLUE}Exiting calculator. Have a great day!{Colors.ENDC}")
            break
            
        if choice not in ['1', '2', '3', '4']:
            print(f"{Colors.FAIL}Invalid choice. Please select 1-5.{Colors.ENDC}")
            continue
            
        num1 = get_number(f"{Colors.BOLD}Enter first number: {Colors.ENDC}")
        num2 = get_number(f"{Colors.BOLD}Enter second number: {Colors.ENDC}")
        
        try:
            if choice == '1':
                result = add(num1, num2)
                op = "+"
            elif choice == '2':
                result = subtract(num1, num2)
                op = "-"
            elif choice == '3':
                result = multiply(num1, num2)
                op = "*"
            elif choice == '4':
                result = divide(num1, num2)
                op = "/"
            
            print(f"\n{Colors.OKGREEN}{Colors.BOLD}RESULT: {num1} {op} {num2} = {result}{Colors.ENDC}")
            
        except ValueError as e:
            print(f"{Colors.FAIL}Error: {e}{Colors.ENDC}")
        
        input(f"\n{Colors.OKCYAN}Press Enter to continue...{Colors.ENDC}")

if __name__ == "__main__":
    main()
