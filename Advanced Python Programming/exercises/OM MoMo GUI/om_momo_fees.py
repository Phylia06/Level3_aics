import math
import os

def clear_screen():
    if os.name == 'nt':  # 'nt' stands for Windows
        os.system('cls')
    else:  # 'posix' stands for Unix/Linux/Mac
        os.system('clear')

networks_and_fees = {
    "momo": {
        "withdrawal": {
            "min_amount": 100,
            "min_fee": 50,
            "max_fee": 3500,
            "fee_percentage": 2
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
        "transfer": {
            "min_amount": 50,
            "max_fee": 1000,
            "fee_percentage": 0.5
        }
    }
}

def get_charges(amount, network, transaction="withdrawal"):
    '''
    If the transaction argument is withdrawal then find withdrawal charges
    else we are getting transfer charges
    '''
    # validating parameters
    # network should be momo or om
    if network.lower() not in ['momo', 'om', 'orange', 'mtn']:
        raise ValueError("Invalid network, expected momo or om")

    if transaction.lower() not in ["withdrawal", "transfer"]:
        raise ValueError("Invalid transaction, expected transaction or withdrawal")

    network_details = networks_and_fees[network.lower()]

    percentage = network_details[transaction].get("fee_percentage", 0)
    min_fee = network_details[transaction].get("min_fee", 0)
    max_fee = network_details[transaction].get("max_fee", 0)

    charges = percentage / 100 * amount

    if charges < min_fee:
        return min_fee
    if charges > max_fee:
        return max_fee
    
    return math.ceil(charges)

def get_withdrawal_plus_sending_charges(amount, network):
    try:
        withdrawal_charges = get_charges(amount, network, "withdrawal")
        amount_to_send = amount + withdrawal_charges
        transfer_charges = get_charges(amount_to_send, network, "transfer")
        final_amount = amount_to_send + transfer_charges

        return final_amount
    except ValueError as e:
        raise e

def get_max_withdrawable_amount(balance, network):
	if network.lower() == 'momo':
		balance_under_2500 = min(balance - 50, 2500)
		balance_under_175k = min( balance / 1.02, 175000 )
		balance_above_175k = balance - 3500
		return max( balance_under_2500, balance_under_175k, balance_above_175k )

	if network.lower() == 'om':
		balance_under_3333 = min(balance - 50, 3_333)
		balance_under_233k = min( balance / 1.015, 233_333 )
		balance_above_233k = balance - 3500
		return max( balance_under_3333, balance_under_233k, balance_above_233k )

def main():
    while True:
        print("Functionalities:")
        print("\t1. Calculate withdrawal fees")
        print("\t2. Calculate transfer fees")
        print("\t3. Calculate withdrawal + transfer fees")
        print("\t4. Calculate max amount withdrawable")

        action = input("Please pick the number of the number of the action you want. (Default 1): ")
        # check if action is an empty string and set it to 1 if it is
        if action == "":
            action = '1'
        
        # check if action is an integer between 1 and 4, raise a ValueError if it isn't
        try:
            action = int(action.strip())
            # check if action is between 1 and 4, raise a ValueError if it isn't
            if action not in range(1, 5): # can also be if action < 1 or action > 4
                raise ValueError("Action must be an integer between 1 and 4")
        except ValueError:
            raise ValueError("Action must be an integer between 1 and 4")
        
        # prompt the user to input a network (options are MoMo and OM, Default is all)
        network = input("Input a network please. Options are all, OM or MoMo. Default (all): ")
        network = network.lower()
        # if network is an empty string, set it to all
        if network == '':
            network = 'all'

        if network not in ["all", "momo", "om"]:
            raise ValueError("Unexpected network. options are om, momo or all")

        # get the amount from the user and convert it to a float
        amount = input("Please input the amount: ")
        try:
            amount = float(amount)
        except ValueError as e:
            raise e

        list_of_results = []
        list_of_networks = ["om", "momo"] if network == 'all' else [network]
        
        # call the corresponding functions based on the action and network options chosen
        if action == 1 or action == 2:
            transaction = "withdrawal" if action == 1 else "transfer"
            """
            The above line does the same as the following code
            transaction = None
            if action == 1:
                transaction = "withdrawal"
            else:
                transaction = "transfer"
            """

            # get charges fee for the networks in list_of_networks
            for network in list_of_networks:
                withdrawal_fee = get_charges(amount, network, transaction)
                list_of_results.append(withdrawal_fee)

        if action == 3:
            transaction = "amount + withdrawal + sending charges"
            # calculate the transfer + withdrawal fee of the amount
            for network in list_of_networks:
                amount_plus_withdrawl_plus_transfer = get_withdrawal_plus_sending_charges(amount, network)
                list_of_results.append(amount_plus_withdrawl_plus_transfer)
        
        if action == 4:
            transaction = "Max withdrawable amount"
            for network in list_of_networks:
                max_withdrawable_amount = get_max_withdrawable_amount(amount, network)
                list_of_results.append(max_withdrawable_amount)
        
        # display the required output to the user
        print(f"\nThe {transaction} results for the different networks")
        print("==========================================")
        for network, result in zip(list_of_networks, list_of_results):
            print(f"{network}\t\t {result}")
        print("==========================================")

        # ask the user if they want to do another operation or to quit (q)
        option = input("Press any key for another operation or q to quit ")
        
        # if the user chooses the quit option, break from the loop
        if option.lower() == 'q':
            break

if __name__ == '__main__':
	main()