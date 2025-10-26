
import os
import random



def print_account_info(customer):
    """ To handle printing user information """
    if "-" not in customer['civic_number']:
        formatted_civic_num = customer['civic_number'][:6] + "-" + customer['civic_number'][6:]
    else:
        formatted_civic_num = customer['civic_number']
    os.system("cls")
    print("-" * 45)
    print(f"{'Name':<23}:{' ' * 3}{customer['last_name']} {customer['first_name']}")
    print(f"{'Civic Number':<23}:{' ' * 3}{formatted_civic_num:>5}")
    print(f"{'Account Number':<23}:{' ' * 3}{customer['account_number']}")
    print(f"{'Account Balance':<23}:{' ' * 3}{customer['account_balance']:.2f} SEK")
    print(f"{'Savings Acount Balance':<23}:{' ' * 3}{customer['savings_account_balance']} SEK")
    print("-" * 45)

def generate_account_number(prefix):
    for i in range(11):
        rand_num = random.randint(1,9)
        prefix += str(rand_num)
    return prefix
