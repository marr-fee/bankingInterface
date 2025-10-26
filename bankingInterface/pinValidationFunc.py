import os

GREEN_TXT_COLR = "\033[32m"
RED_TXT_COLR = "\033[31m"
BOLD_TXT = "\033[1m"
RESET = "\033[0m"


# To validate 4 digit pin
def validate_pin(pin, bank_customers):
    valid_pin_numbers = "0123456789"

    if not all(char in valid_pin_numbers for char in str(pin)):
        os.system("cls")
        print(f"{RED_TXT_COLR}You can only use numbers (0-9){RESET}")
        return False

    if not pin.strip():
        os.system("cls")
        print(f"{RED_TXT_COLR}Error. Field cannot be left empty{RESET}")
        return False

    if len(pin) != 4:
        os.system("cls")
        print(f"{RED_TXT_COLR}Invalid pin. Please enter a valid 4 digit pin{RESET}")
        return False

    for user in bank_customers:
        if user["pin"] == pin:
            os.system("cls")
            print(f"{RED_TXT_COLR}This pin is already in use. Please choose a new pin{RESET}")
            return False

    return True


# To validate new user pin confirmation
def validate_new_user_pin(pin, confirm_pin):
    if len(pin) == 4 and pin == confirm_pin:
        os.system("cls")
        print(f"\n{GREEN_TXT_COLR}Account created successfully{RESET}")
        return True
        
    elif not confirm_pin.strip():
        os.system("cls")
        print(f"{RED_TXT_COLR}Error. Field cannot be left empty{RESET}")
        return False
    elif len(pin) == 4 and pin != confirm_pin:
        os.system("cls")
        print(f"\n{RED_TXT_COLR}Passwords do not match, please retry{RESET}")
        return False

    return True


# To validate existing user log in
def validate_existing_user_pin(pin, customer, bank_customers):
    if not pin.strip() or len(pin) != 4 or not pin.isdigit():
        os.system("cls")
        print(f"{RED_TXT_COLR}Invalid pin format.{RESET}")
        return False


    for user in bank_customers:
        if user["pin"] == pin:
            customer.clear()
            customer.update(user)
            return True
    os.system("cls")
    print(f"{RED_TXT_COLR}Pin not found.{RESET}")
    return False


# To handle and validate changing user 4 digit pin
def change_pin(customer, bank_customers):    
    while True:
        valid_pin_numbers = "0123456789"
        current_pin = input("Please input your current pin: ")

        if not all(char in valid_pin_numbers for char in str(current_pin)):
            os.system("cls")
            print(f"{RED_TXT_COLR}Error. You can only use numbers (0-9){RESET}")
            continue
        elif not current_pin.strip():
            os.system("cls")
            print(f"{RED_TXT_COLR}Error. Field cannot be left empty{RESET}")
            continue
        elif len(current_pin) != 4:
            os.system("cls")
            print(f"{RED_TXT_COLR}Invalid pin. Please enter a valid 4 digit pin{RESET}")
            continue
        elif current_pin != customer["pin"]:
            os.system("cls")
            print(f"{RED_TXT_COLR}Error. Pin is incorrect.{RESET}")
            continue
        else:
            break
    while True:
        pin = input("Please input your new 4 digit pin: ").strip()
        confirm_pin = input("Please confirm new pin: ").strip()

        if len(pin) == 4 and pin == confirm_pin:
            os.system("cls")
            print(f"\n{GREEN_TXT_COLR}Password changed successfully{RESET}")
            customer["pin"] = pin
            break    
        elif not confirm_pin:
            os.system("cls")
            print(f"{RED_TXT_COLR}Error. Field cannot be left empty{RESET}")
            continue
        elif len(pin) == 4 and pin != confirm_pin:
            os.system("cls")
            print(f"\n{RED_TXT_COLR}Passwords do not match, please retry{RESET}")
            continue
        else:
            continue

    for user in bank_customers:
        if user["pin"] == current_pin:
            user["pin"] = pin