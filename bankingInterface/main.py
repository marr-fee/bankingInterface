# 27243919109

import os
import random
import pinValidationFunc as pinVal
import textAmountValidationFunc as txtAmountVal
import transactions as tr
import utils as util

GREEN_TXT_COLR = "\033[32m"
RED_TXT_COLR = "\033[31m"
BOLD_TXT = "\033[1m"
RESET = "\033[0m"

# ===========================================================================
# MAIN PROGRAM
# ===========================================================================
def main():
    bank_customers = []
    current_customer = {}
    bank_prefix = 'OKIB-'

    print("Welcome to our bank!")
    while True: 
        # os.system("cls")
        print("\nFor new users input (1)")
        print("For existing users input (2)")

        user_status = input("\nPlease select an option (1 or 2): ")
        valid_input = ["1", "2"]
        if user_status not in valid_input:
            os.system("cls")
            print(f"{RED_TXT_COLR}Invalid command. Please select 1 or 2{RESET}")
            continue

        if user_status == "1":
            os.system("cls")
            while True:
                while True:
                    first_name = input("Enter Your First Name: ")
                    valid_input = txtAmountVal.validate_text_and_amount_input(first_name, "text")
                    if not valid_input:
                        continue
                    else:
                        os.system("cls")
                        break

                while True:
                    last_name = input("Enter Your Last Name: ")
                    valid_input = txtAmountVal.validate_text_and_amount_input(last_name, "text")
                    if not valid_input:
                        continue
                    else:
                        os.system("cls")
                        break

                while True:
                    civic_number = input("Enter Your Civic Number in this format (YYMMDD-XXXX): ")
                    valid_input = txtAmountVal.validate_text_and_amount_input(civic_number, "civic number")
                    if not valid_input:
                        continue
                    else:

                        if "-" not in civic_number:
                            civic_number = civic_number[:6] + "-" + civic_number[6:]
                        else:
                            civic_number = civic_number
                        os.system("cls")
                        break

                while True:
                    initial_deposit = input("How much would you like to open your account with?: ")
                    valid_input = txtAmountVal.validate_text_and_amount_input(initial_deposit, "number")
                    if not valid_input:
                        continue
                    else:
                        os.system("cls")
                        break

                while True:
                    pin = input("Choose Your 4 digit pin (0-9): ")
                    passed = pinVal.validate_pin(pin, bank_customers)
                    if not passed:
                        continue
                    else:
                        os.system("cls")
                        break

                while True:

                    confirm_pin = input("Confirm Your 4 digit pin: ")
                    passed = pinVal.validate_new_user_pin(pin, confirm_pin)
                    if not passed:  
                        continue
                    else:
                        os.system("cls")
                        break

                while True:
                    account_number = util.generate_account_number(bank_prefix)
                    valid_acc_num = txtAmountVal.validate_acc_num(account_number, bank_customers)
                    if valid_acc_num:
                        break

                new_customer_object = {
                    "first_name": first_name.capitalize(),
                    "last_name": last_name.capitalize(),
                    "civic_number": civic_number,
                    "account_number": account_number,
                    "account_balance": int(initial_deposit),
                    "savings_account_balance": 0,
                    "interest_rate": 0,
                    "credit_notifications": [],
                    "debit_notifications": [],
                    "pin": pin
                }

                bank_customers.append(new_customer_object)
                current_customer.clear()
                current_customer.update(new_customer_object)

                break

        elif user_status == "2":
            print("Existing user")
            while True:
                pin = input("Please enter your 4 digit pin: ")
                is_valid_pin = pinVal.validate_existing_user_pin(pin, current_customer, bank_customers)
                if not is_valid_pin:
                    continue
                else:
                    print("\nWelcome Back!")
                    break

    # ===========================================================================
    # MAIN BANK PROGRAM
    # ===========================================================================
        while True:
            print()
            print(f"{BOLD_TXT}-{RESET}" * 50)
            print("Please select an action from the menu below:")
            print(f"{BOLD_TXT}-{RESET}" * 50)
            print("1 - Deposit Cash")
            print("2 - Withdraw Cash from Main Account")
            print("3 - Transfer Money")
            print("4 - Check Account Information")
            print("5 - Open a Savings Account")
            print("6 - Check Interest Rates on Savings")
            print("7 - Calculate End-of-Period Savings")
            print("8 - Check Notifications")
            print("9 - Change PIN")
            print("E - Log Out of the Bank App")
            print(f"{BOLD_TXT}-{RESET}" * 50)

            selected_action = input("Enter the number corresponding to the action you'd like to perform: ")
            passed_validation = txtAmountVal.validate_text_and_amount_input(selected_action, "number")
            
            if not passed_validation:
                continue     
            else:
                if selected_action == "1":
                    os.system('cls')
                    while True:
                        amount_input = input("How much would you like to deposit?: ")
                        is_valid = txtAmountVal.validate_text_and_amount_input(amount_input, "number")
                        if not is_valid:
                            continue
                        else:
                            os.system('cls')
                            tr.make_deposit(amount_input, current_customer, bank_customers)
                            break
                elif selected_action == "2":
                    os.system('cls')
                    while True:
                        amount_input = input("How much would you like to withdraw?: ")
                        is_valid = txtAmountVal.validate_text_and_amount_input(amount_input, "number")
                        if not is_valid:
                            continue
                        elif current_customer["account_balance"] < int(amount_input):
                            print(f"{RED_TXT_COLR}Insufficient balance to make this withdrawal.{RESET}")
                            continue
                        elif (int(amount_input) % 100) != 0:
                            print(f"{RED_TXT_COLR}Only 100 SEK notes available.{RESET}")
                            continue
                        else:
                            os.system('cls')
                            tr.make_withdrawal(amount_input, current_customer, bank_customers)
                            break
                elif selected_action == '3':
                    os.system('cls')
                    tr.handle_transfer(bank_customers, current_customer, bank_prefix)

                elif selected_action == "4":
                    os.system('cls')
                    util.print_account_info(current_customer)
                    continue
                elif selected_action == "5":
                    os.system('cls')
                    print("\nPlease select a savings period:")
                    print("1 - 6 months (Interest rate: 2%)")
                    print("2 - 1 year   (Interest rate: 5%)")
                    print("3 - 5 years  (Interest rate: 10%)")

                    while True:
                        savings_period = input("Enter the number corresponding to your savings period (1, 2, or 3): ")
                        if savings_period not in ["1", "2", "3"]:
                            os.system('cls')
                            print(f"{RED_TXT_COLR}Invalid selection. Please choose 1, 2, or 3.{RESET}")
                            continue
                        else:
                            os.system('cls')
                            break

                    while True:
                        savings_amount_input = input("Enter the amount you would like to save: ")
                        if not txtAmountVal.validate_text_and_amount_input(savings_amount_input, "number"):
                            continue
                        else:
                            os.system('cls')
                            savings_amount = float(savings_amount_input)
                            tr.open_savings_account(savings_period, savings_amount, current_customer, bank_customers)
                            break
                elif selected_action == "6":
                    if current_customer["savings_account_balance"] == 0:
                        os.system('cls')
                        print("\nYou currently have no savings, therefore interest rate is 0%")
                    else:
                        os.system('cls')
                        print(f"{'Your current interest rate is':<3}: {current_customer['interest_rate']:>3}%")
                elif selected_action == "7":
                    os.system('cls')
                    account_bal = float(current_customer["account_balance"])
                    savings_acc_bal = float(current_customer["savings_account_balance"])
                    interest_rate = float(current_customer["interest_rate"]) / 100
                    end_of_year_balance = account_bal + (savings_acc_bal * ( 1 + interest_rate ))    

                    print(f"{'\nAt the end of the savings period your balance would be':<3}: {end_of_year_balance:>3.2f}")

                elif selected_action == '8':
                    os.system('cls')
                    tr.display_notification(bank_customers, current_customer)
                elif selected_action == "9":
                    os.system('cls')
                    pinVal.change_pin(current_customer, bank_customers)
                elif selected_action.upper() == "E":
                    os.system('cls')
                    print("Logging Out...")
                    
                    current_customer.clear()
                    break


if __name__ == "__main__":
    main()