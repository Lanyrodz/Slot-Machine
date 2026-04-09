#Programmer: Melany Garcia Rodriguez

import random

def spin_row():
    symbols = ['🍒', '⭐', '💎', '🔔', '7️⃣']

    results = []

    return [random.choice(symbols) for symbol in range(3)]

def print_row(row):
    print(" | ".join(row))

def get_payout(row, bet):
    if row[0] == row[1] == row[2]:
        if row[0] == '🍒':
            return bet * 3
        elif row[0] == '🔔':
            return bet * 4
        elif row[0] == '⭐':
            return bet * 5
        elif row[0] == '7️⃣':
            return bet * 10
        elif row[0] == '💎':
            print(f"*************************************")
            print(f"CONGRATULATIONS! You hit the jackpot!")
            print(f"*************************************")
            return bet * 20
    return 0

def main():

    print("***********************")
    print("Welcome to Python Slots")
    print("***********************")
    print("Symbols: 🍒 ⭐ 💎 🔔 7️⃣")
    balance = input("Input amount you would like to play with: ")

    if not balance.isdigit():
        print("Invalid input. Please enter a valid amount.")

    balance = int(balance)

    if balance <= 0:
        print("Insufficient funds")

    while balance > 0:
        print(f"***************************")
        print(f"Current balance: ${balance}")
        print(f"***************************")

        bet = input("Place yor bet amount: ")

        if not bet.isdigit():
            print("Please enter a valid number")
            continue

        bet = int(bet)

        if bet > balance:
            print("Insufficient funds")
            continue

        if bet <= 0:
            print("Bet must be greater than 0")
            continue

        balance -= bet

        row = spin_row()
        print("Spinning...\n")
        print_row(row)

        payout = get_payout(row, bet)

        if payout > 0:
            print(f"You won ${payout}")
        else:
            print(f"You lost this round")

        balance += payout

        if balance == 0:
            break

        play_again = input("Would you like to spin again? (Y/N): ").upper()

        if play_again != 'Y':
            break

    print(f"********************************************")
    print(f"Game Over! Your final balance is ${balance}.")

if __name__ == "__main__":
    main()
