import random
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

def get_computer_choice():
    return random.choice(['rock', 'paper', 'scissors'])

def determine_winner(user, computer):
    if user == computer:
        return "tie"
    elif (user == 'rock' and computer == 'scissors') or \
         (user == 'scissors' and computer == 'paper') or \
         (user == 'paper' and computer == 'rock'):
        return "user"
    else:
        return "computer"

def show_header():
    print(f"\n{Colors.HEADER}{Colors.BOLD}==================================={Colors.ENDC}")
    print(f"{Colors.HEADER}{Colors.BOLD}    ROCK-PAPER-SCISSORS SHOWDOWN   {Colors.ENDC}")
    print(f"{Colors.HEADER}{Colors.BOLD}==================================={Colors.ENDC}")

def main():
    user_score = 0
    computer_score = 0
    
    while True:
        show_header()
        print(f"{Colors.BOLD}Current Score: {Colors.OKGREEN}User {user_score}{Colors.ENDC} - {Colors.FAIL}Computer {computer_score}{Colors.ENDC}")
        print(f"\n{Colors.OKCYAN}Choose your weapon:{Colors.ENDC}")
        print("1. Rock")
        print("2. Paper")
        print("3. Scissors")
        print("4. Exit Game")
        
        choice = input(f"\n{Colors.BOLD}Enter choice (1-4): {Colors.ENDC}").strip()
        
        if choice == '4':
            print(f"\n{Colors.OKBLUE}Thanks for playing! Final Score: User {user_score} - Computer {computer_score}{Colors.ENDC}")
            break
            
        choices_map = {'1': 'rock', '2': 'paper', '3': 'scissors'}
        if choice not in choices_map:
            print(f"{Colors.FAIL}Invalid choice. Please pick 1-4.{Colors.ENDC}")
            continue
            
        user_choice = choices_map[choice]
        computer_choice = get_computer_choice()
        
        print(f"\n{Colors.BOLD}You chose: {Colors.OKBLUE}{user_choice.upper()}{Colors.ENDC}")
        print(f"{Colors.BOLD}Computer chose: {Colors.WARNING}{computer_choice.upper()}{Colors.ENDC}")
        
        winner = determine_winner(user_choice, computer_choice)
        
        if winner == "tie":
            print(f"\n{Colors.WARNING}{Colors.BOLD}IT'S A TIE!{Colors.ENDC}")
        elif winner == "user":
            print(f"\n{Colors.OKGREEN}{Colors.BOLD}YOU WIN THIS ROUND!{Colors.ENDC}")
            user_score += 1
        else:
            print(f"\n{Colors.FAIL}{Colors.BOLD}COMPUTER WINS THIS ROUND!{Colors.ENDC}")
            computer_score += 1
            
        play_again = input(f"\nPlay another round? (y/n): ").strip().lower()
        if play_again not in ['y', 'yes']:
            print(f"\n{Colors.OKBLUE}Thanks for playing! Final Score: User {user_score} - Computer {computer_score}{Colors.ENDC}")
            break

if __name__ == "__main__":
    main()
