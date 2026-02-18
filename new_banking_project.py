# Simple Banking System
balance = 0
print('Welcome to your banking app!')

while True:
    print('\nWhat do you want to do?')
    print('1. Check Balance')
    print('2. Deposit Money')
    print('3. Withdraw Money')
    print('4. Exit')

    choice = input('Enter choice (1-4): ')

    if choice == '1':
        print(f'Your balance is : R{balance}')

    elif choice == '2':
        try:
            amount = float(input('Enter amount to deposit: R'))
            balance += amount
            print(f'R{amount} deposited. New balance: R{balance}')
        except ValueError:
            print('Please enter numbers only.')

    elif choice == '3':
        try:
            amount = float(input('Enter amount to withdraw: R'))
            if amount > balance:
                print('Insufficient funds!')
            else:
                balance -= amount
                print(f'R{amount} withdrawn. New balance: R{balance}')
        except ValueError:
            print('Please enter numbers only.')

    elif choice == '4':
        print('Thank you for using the banking system. Goodbye!')
        break

    else:
        print('Invalid choice, try again.')
        
