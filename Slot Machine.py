# Python Slot Machine
import random

def spin(): # Generates a random result
    symbols = [ "💵", "🤑", "💲", "🌭", "🍕"]
    return[random.choice(symbols) for i in range(3)]
def print_row(row):
    print(" | ".join(row))
def get_payout(row, bet): # Checks if the player won
    if row[0] == row[1] == row[2]:
        return bet*3
    return 0 # else, stops the function

def main():
    balance = 100
    print("$$$$$$$$$$$$$$$$$$$$$$$$$$$")
    print("Welcome to the Slot Machine")
    print("Symbols: 💵🤑💲🌭🍕")
    print("$$$$$$$$$$$$$$$$$$$$$$$$$$$")

    while balance > 0:
        print(f"\nYour current balance is {balance}")
        bet = input("Enter your bet: ")

        if not bet.isdigit(): # Checks if bet is a digit or not
            print("Invalid input")
            continue
        bet = int(bet) # Converts bet to a string as if was first a string

        if bet > balance: # Checks if bet is greater than balance
            print("Insufficient funds")
            continue

        elif bet <= 0: # Checks if bet is equal to or lower than zero
            print("Invalid Input")
            continue


        balance -= bet
        row = spin()
        print_row(row)
        get_payout(row, bet)
        payment = get_payout(row, bet)

        if payment > 0:
            print(f"You win {payment}")
        else:
            print("Better luck next time")
        balance += payment




if __name__ == "__main__":
    main()