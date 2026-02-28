ntwk_fees = {
    "momo": {
        "withdrawal": {
            "min_amount": 100,
            "min_fees": 50,
            "max_fees": 3500,
            "fee_percentage":2
        },
        "transfer": {
            "min_amount": 0,
            "max_fee": 500,
            "fee_percentage": 0.5
        }
    },
    "om": {
        "withdrawal": {
            "min_amount": 50,
            "min_fee": 50,
            "max_fee": 3500,
            "fee_percentage": 1.5
        },
        "tranfer": {
            "min_amount": 50,
            "max_fee": 1000,
            "fee_percenatge": 0.5
        }
    }
}

def get_charges(amount, network, for_withdrawal=True):
    
    network_detail = ntwk_fees[network.lower()]
    transaction = "withdrawal" if for_withdrawal else "transfer"
    percentage = network_detail[transaction].get("fee_percentage", 0)
    min_fee = network_detail[transaction].get("min_fee", 0)
    max_fee = network_detail[transaction].get("max_fee", 0)

    charges = percentage * amount
    if charges < min_fee:
        return min_fee
    if charges > max_fee:
        return max_fee
    return round(charges, -2)

def get_withdrawal_sending_charges(amount, network):
    withdrawal_charges = get_charges(amount, network, withdrawal=True)
    transfer_charges = get_charges(str(amount), network, withdrawal=True)
    return withdrawal_charges + transfer_charges

def get_max_withdrawal_amount(balance, network):
    if network.lower() == 'momo':
        balance_under_2500 = min(balance -50, 2500)
        balance_under_175k = min(balance / 1.02, 175000)
        balance_abv_175k = balance - 3500
        return max( balance_under_2500, balance_under_175k, balance_abv_175k)
    
    if network.lower() == 'om':
        balance_under_3333 = min(balance -50, 3_333)
        balance_under_233k = min(balance / 1.015, 233_333)
        balance_abv_233k = balance - 3333
        return max( balance_under_2500, balance_under_233k, balance_abv_233k)
    
def main():
    while True:
        print("Functionalities: ")
        print("\t1. Calculate withdrawal fees")
        print("\t2. Calculate transfer fees ")
        print("\t3. Calculate withdrawal + transfer fees")
        print("\t4. Calculate max amount withdrawable")

        action = input("Please pick the number of action you want. (Default 1)")
        try:
            action = int(action.strip())
        except ValueError:
        raise ValueError("Action must be an integer between 1 and 4")

        if __name__ == '__main__':
            main()
