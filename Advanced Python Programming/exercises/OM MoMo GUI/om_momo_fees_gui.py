import tkinter as tk
from tkinter import ttk
from om_momo_fees import *

# Main App Window
root = tk.Tk()
root.title("Transaction Charge Calculator")
root.geometry("400x300")


def calculate_charges():
    network = network_var.get()
    amount = amount_entry.get()
    transaction_type = transaction_type_var.get()

    if transaction_type.lower() in ['withdrawal','transfer']:
        result=get_charges(float(amount),network,transaction_type.lower())
    elif transaction_type =='Withdrawal + transfer':
        result=get_withdrawal_plus_sending_charges(float(amount),network)
    elif transaction_type == 'Max Withdrawable Amount':
        result=get_max_withdrawable_amount(float(amount),network)

    # print(transaction_type)
    
    result_label.config(
        text=f"network: {network}\nTransaction Type: {transaction_type}\nCharges: {result:.2f}"
    )

transaction_frame = tk.Frame(root)
transaction_frame.pack(padx=20, pady=20)

# Network selection
tk.Label(transaction_frame, text="Select network:").grid(row=0, column=0, sticky="w")
network_var = tk.StringVar(value="Both")
network_dropdown = ttk.Combobox(
    transaction_frame, textvariable=network_var, state="readonly", 
    values=["OM", "MoMo", "Both"]
)
network_dropdown.grid(row=0, column=1, padx=10, pady=5)

# Amount input
tk.Label(transaction_frame, text="Enter Amount:").grid(row=1, column=0, sticky="w")
amount_entry = tk.Entry(transaction_frame)
amount_entry.grid(row=1, column=1, padx=10, pady=5)

# Transaction type selection
tk.Label(transaction_frame, text="Transaction Type:").grid(row=2, column=0, sticky="w")
transaction_type_var = tk.StringVar(value="Withdrawal")
transaction_dropdown = ttk.Combobox(
    transaction_frame, textvariable=transaction_type_var, state="readonly",
    values=["Withdrawal", "Transfer", "Withdrawal + Transfer", "Max Withdrawable Amount"]
)
transaction_dropdown.grid(row=2, column=1, padx=10, pady=5)

# Calculate button
calculate_button = tk.Button(transaction_frame, text="Calculate", command=calculate_charges)
calculate_button.grid(row=3, column=0, columnspan=2, pady=10)

# Result display
result_label = tk.Label(transaction_frame, text="", font=("Arial", 12), fg="blue")
result_label.grid(row=4, column=0, columnspan=2, pady=10)


root.mainloop()
