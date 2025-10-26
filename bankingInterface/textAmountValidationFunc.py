import os

GREEN_TXT_COLR = "\033[32m"
RED_TXT_COLR = "\033[31m"
BOLD_TXT = "\033[1m"
RESET = "\033[0m"

# To validate user amount, text and civic number input
def validate_text_and_amount_input(user_input, input_type):
    if not user_input.strip():
        os.system("cls")
        print(f"{RED_TXT_COLR}Error. Field cannot be left empty.{RESET}")
        return False
    
    if input_type == "number": 
        if user_input.replace(" ", "").isalpha():
            if user_input.upper() == 'E':
                return True
            else:
                os.system("cls")
                print(f"{RED_TXT_COLR}Please enter a valid amount (numbers only).{RESET}")
                return False
        elif float(user_input) <= 0:
            os.system("cls")
            print(f"{RED_TXT_COLR}Amount must be greater than zero.{RESET}")
            return False
        else:
            return True

    if input_type == "civic number":
        valid_inputs = "0123456789-"
        if not all(char in valid_inputs for char in user_input):
            os.system("cls")
            print(f"{RED_TXT_COLR}Please enter a valid Civic Number{RESET}")
            return False
        if len(user_input) > 11 or len(user_input) < 10:
            os.system("cls")
            print(f"{RED_TXT_COLR}Invalid Civic Number{RESET}")
            return False
        else:
            if "-" not in user_input:
                formatted = user_input[:6] + "-" + user_input[6:]
            else:
                formatted = user_input

            split_input = formatted.split("-")
            if len(split_input) != 2:
                print(f"{RED_TXT_COLR}Invalid Civic Number format{RESET}")
                return False
            
            date_section = split_input[0]
            four_digit_section = split_input[1]

            if len(date_section) != 6 or len(four_digit_section) != 4:
                os.system("cls")
                print(f"{RED_TXT_COLR}Invalid Civic Number{RESET}")
                return False
            return True
            
    if input_type == "text":
        if not user_input.replace(" ", "").isalpha():
            os.system("cls")
            print(f"{RED_TXT_COLR}Please enter a valid name (letters only).{RESET}")
            return False
        return True    
    
    return False

def validate_acc_num(acc_num, bank_customers):
    for customer in bank_customers:
        existing_acc_nm = customer.get('account_number', None)
        if acc_num == existing_acc_nm:
            return False
    return True
