class Atm:

    def __init__(self):
        self.pin = ''
        self.balance = 0
        self.menu()

    def menu(self):
        while True:
            user_input = input("""
Hello, How would you like to proceed?
1. Create PIN
2. Deposit
3. Withdraw
4. Check Balance
5. Exit
""")

            if user_input == '1':
                self.create_pin()
            elif user_input == '2':
                self.deposit()
            elif user_input == '3':
                self.withdraw()
            elif user_input == '4':
                self.check_balance()
            elif user_input == '5':
                print('Bye')
                break

    def create_pin(self):
        self.pin = input('Enter your PIN: ')
        print('PIN set successfully')

    def deposit(self):
        temp = input('Enter the PIN: ')
        if temp == self.pin:
            amount = int(input('Enter deposit amount: '))
            self.balance += amount
            print('Deposit successful')
        else:
            print('Invalid PIN')

    def withdraw(self):
        temp = input('Enter the PIN: ')
        if temp == self.pin:
            amount = int(input('Enter withdraw amount: '))
            if amount <= self.balance:
                self.balance -= amount
                print('Withdraw successful')
            else:
                print('Insufficient funds')
        else:
            print('Invalid PIN')

    def check_balance(self):
        temp = input('Enter the PIN: ')
        if temp == self.pin:
            print('Balance:', self.balance)
        else:
            print('Invalid PIN')
