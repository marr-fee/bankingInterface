import os

GREEN_TXT_COLR = "\033[32m"
RED_TXT_COLR = "\033[31m"
BOLD_TXT = "\033[1m"
RESET = "\033[0m"

# To handle making deposits
def make_deposit(amount, customer, bank_customers):
    customer["account_balance"] += int(amount)
    for user in bank_customers:
        if user["pin"] == customer["pin"]:
            user["account_balance"] += int(amount)
            break
    os.system('cls')
    print(f"{GREEN_TXT_COLR}{amount} SEK Deposit successful{RESET}")
    print(f"{"Account Balance":<3}: {GREEN_TXT_COLR}{customer['account_balance']:>2.2f} SEK{RESET}")
    

# To handle making withdrawals
def make_withdrawal(amount, customer, bank_customers):
    customer["account_balance"] -= int(amount)
    for user in bank_customers:
        if user["pin"] == customer["pin"]:
            user["account_balance"] -= int(amount)
            break
    os.system('cls')
    print(f"{RED_TXT_COLR}{amount} SEK{RESET} Withdrawal successful")
    print(f"{"Account Balance":<3}: {customer['account_balance']:>2.2f} SEK")


# To handle savings account creation
def open_savings_account(savings_period, savings_amount, customer, bank_customers):
    if savings_period == "1":
        interest_rate = 2
    elif savings_period == "2":
        interest_rate = 5
    elif savings_period == "3":
        interest_rate = 10
    customer["savings_account_balance"] = savings_amount
    customer["account_balance"] -= savings_amount
    customer["interest_rate"] = interest_rate

    for user in bank_customers:
        if user["pin"] == customer["pin"]:
            user["savings_account_balance"] = savings_amount
            user["interest_rate"] = interest_rate
            user["account_balance"] -= savings_amount
            break
    os.system('cls')
    print(f"\n{GREEN_TXT_COLR}Savings account created successfully!{RESET}")
    print(f"Savings amount: {GREEN_TXT_COLR}{savings_amount}{RESET}")
    print(f"Interest rate: {GREEN_TXT_COLR}{interest_rate}%{RESET}")

def handle_transfer(bank_customers, current_customer, prefix):
    os.system('cls')
    transaction_done = False
    while not transaction_done:
        print("===== Bank Transfer =====")
        try:
            print("E) to Exit")
            destination_acc_number = input("Please Enter The Recipient Account Number (11 digits): ").strip()
            if destination_acc_number.upper() == 'E':
                break
            destination_acc_number = int(destination_acc_number)
            dest_acc = str(destination_acc_number)
            if len(dest_acc) != 11:
                print(f"{RED_TXT_COLR}Account Number Is Invalid{RESET}")
                continue
            target_account_num = prefix + dest_acc
            for customer in bank_customers:
                acc_num = customer.get('account_number', None)
                acc_first_name = customer.get('first_name', 'Unknown')
                acc_last_name = customer.get('last_name', 'unknown')
               
                if acc_num == target_account_num and acc_num != current_customer['account_number']:
                    os.system('cls')
                    print(f"\n===== Destination Account =====")
                    print(f"{'Account Name':<16}: {acc_last_name} {acc_first_name}")
                    print(f"{'Account Number':<16}: {acc_num}")
                    while True:
                        min_transfer = 10
                        charges = 2
                        try:
                            print("E) to Exit")
                            amount = input("Enter Amount: ").strip()
                            if amount.upper() == 'E':
                                break
                            amount = int(amount) 
                            if amount < min_transfer:
                                os.system('cls')
                                print(f"{RED_TXT_COLR}Minimum Transfer amount is {min_transfer}{RESET}")
                                continue
                            elif amount > (current_customer['account_balance'] + charges):
                                os.system('cls')
                                print(f"{RED_TXT_COLR}Insufficient Balance To Complete This Transaction{RESET}")
                                continue
                            else:
                                try:
                                    make_transfer(customer, current_customer, amount, bank_customers)
                                    transaction_done = True
                                    break
                                except:
                                    print(f"{RED_TXT_COLR}An Error Occured While Making The Transfer{RESET}")
                                    break
                        except ValueError:
                            os.system('cls')
                            print(f"{RED_TXT_COLR}Please Enter Valid digits{RESET}")    


        except ValueError:
            os.system('cls')
            print(f"{RED_TXT_COLR}Please Enter Valid digits{RESET}")


def make_transfer(destination, sender, amount, bank_customers):
    if destination:
        des_account_bal = destination.get('account_balance', None)
        sender_acc_bal = sender.get('account_balance', None)

        if des_account_bal is not None and sender_acc_bal is not None:
            des_account_bal += amount
            sender_acc_bal -= amount
            sender['account_balance'] = sender_acc_bal
            destination['account_balance'] = des_account_bal

            for customer in bank_customers:
                if customer['account_number'] == sender['account_number']:
                    customer['account_balance'] = sender['account_balance']
                    send_transaction_notification(destination, amount, customer, '+')
                    send_transaction_notification(destination, amount, customer, '-')
                    print(f"{GREEN_TXT_COLR}TRANSACTION SUCCESSFUL ✅{RESET}")


    else:
        print(f"{RED_TXT_COLR}SOMETHING WENT WRONG. PLEASE TRY AGAIN.{RESET}")


def send_transaction_notification(reciever, amount, sender, type):
    if type == '+':
        message = f"You Recieved {BOLD_TXT}{amount}{RESET} SEK From {BOLD_TXT}{sender['last_name']} {sender['first_name']}{RESET}. Your New Account Balance is {BOLD_TXT}{reciever['account_balance']}{RESET} SEK."
        message_envelope = {
            'message': message,
            'read': False
        }
        reciever["credit_notifications"].append(message_envelope)
    elif type == '-':
        message = f"You Sent {BOLD_TXT}{amount}{RESET} SEK To {BOLD_TXT}{reciever['last_name']} {reciever['first_name']}{RESET}. Your New Account Balance is {BOLD_TXT}{sender['account_balance']}{RESET} SEK."
        message_envelope = {
            'message': message,
            'read': False
        }
        sender["debit_notifications"].append(message_envelope)


def display_notification(bank_customers, current_customer):
    print(f"{BOLD_TXT}-{RESET}" * 50)
    print("NOTIFICATIONS".center(50))
    print(f"{BOLD_TXT}-{RESET}" * 50)
    for customer in bank_customers:
        if customer["account_number"] == current_customer["account_number"]:
            if not customer['debit_notifications'] and not customer['credit_notifications']:
                print(f"\nNo Notifications To Show".center(50))
            else:
                for notification in customer['credit_notifications']:
                    print(f"\n>> {notification['message']}")
                    notification['read'] = True
                for notification in customer['debit_notifications']:
                    print(f"\n>> {notification['message']}")
                    notification['read'] = True
         

