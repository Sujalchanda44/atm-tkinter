import tkinter as tk

window = tk.Tk()
window.title("ATM Simulator")
balance = 1000
choice = tk.StringVar()

tk.Label(window, text="Amount in whole rupees").pack(pady=5)
entry = tk.Entry(window, width=30)
entry.pack()
result = tk.Label(window, text="Choose an action.", width=36)
result.pack(pady=5)

def add_button(name):
    button = tk.Button(window, text=name, width=20,
                       command=lambda: choice.set(name))
    button.pack(pady=2)

add_button("Deposit")
add_button("Withdraw")
add_button("Check balance")
add_button("Exit")
window.protocol("WM_DELETE_WINDOW", lambda: choice.set("Exit"))

while True:
    window.wait_variable(choice)
    action = choice.get()
    if action == "Exit":
        break
    if action == "Check balance":
        result.config(text=f"Balance: Rs. {balance}")
    else:
        value = entry.get().strip()
        if not value.isdecimal() or len(value) > 9:
            result.config(text="Enter 1 to 9 digits.")
        elif int(value) == 0:
            result.config(text="Enter a positive amount.")
        elif action == "Withdraw" and int(value) > balance:
            result.config(text="Insufficient balance.")
        else:
            if action == "Deposit":
                balance += int(value)
            else:
                balance -= int(value)
            result.config(text=f"Balance: Rs. {balance}")
            entry.delete(0, tk.END)

window.destroy()
