"""Exercise the ATM's real Tkinter controls in a hidden desktop window."""

import runpy
import tkinter as tk
import unittest
from pathlib import Path
from unittest.mock import patch


APP = Path(__file__).resolve().parents[1] / "atm_tkinter.py"


class ATMTests(unittest.TestCase):
    def run_session(self, *steps):
        """Each step gives a button, the amount to type and the expected message."""
        window = tk.Tk()
        window.withdraw()
        def close_if_open():
            if window.children:
                window.destroy()

        self.addCleanup(close_if_open)
        wait = window.wait_variable
        actions = iter([*steps, ("Exit", "", None)])
        expected = "Choose an action."

        def next_click(choice):
            nonlocal expected
            widgets = window.winfo_children()
            entry = next(w for w in widgets if isinstance(w, tk.Entry))
            status = [w for w in widgets if isinstance(w, tk.Label)][-1]
            buttons = {w["text"]: w for w in widgets if isinstance(w, tk.Button)}

            # The previous action has finished when the ATM waits for a new one.
            self.assertEqual(status["text"], expected)
            name, amount, expected = next(actions)
            entry.delete(0, tk.END)
            entry.insert(0, amount)
            window.after_idle(buttons[name].invoke)
            timeout = window.after(3000, lambda: choice.set("Timeout"))
            wait(choice)
            window.after_cancel(timeout)
            self.assertEqual(choice.get(), name)

        # Use our window so every click goes through the program's own event loop.
        window.wait_variable = next_click
        with patch.object(tk, "Tk", return_value=window):
            runpy.run_path(str(APP))
        self.assertIsNone(expected, "The session ended before Exit.")
        self.assertFalse(window.children, "The ATM should close on Exit.")

    def test_opening_balance(self):
        self.run_session(("Check balance", "", "Balance: Rs. 1000"))

    def test_deposit(self):
        self.run_session(("Deposit", "500", "Balance: Rs. 1500"))

    def test_withdrawal(self):
        self.run_session(("Withdraw", "300", "Balance: Rs. 700"))

    def test_multiple_transactions(self):
        self.run_session(
            ("Deposit", "500", "Balance: Rs. 1500"),
            ("Withdraw", "300", "Balance: Rs. 1200"),
            ("Check balance", "", "Balance: Rs. 1200"),
        )

    def test_full_withdrawal(self):
        self.run_session(("Withdraw", "1000", "Balance: Rs. 0"))

    def test_overdraft(self):
        self.run_session(
            ("Withdraw", "1001", "Insufficient balance."),
            ("Check balance", "", "Balance: Rs. 1000"),
        )

    def check_invalid_amount(self, value, message="Enter 1 to 9 digits."):
        self.run_session(
            ("Deposit", value, message),
            ("Check balance", "", "Balance: Rs. 1000"),
        )

    def test_blank_amount(self):
        self.check_invalid_amount("")

    def test_text_amount(self):
        self.check_invalid_amount("abc")

    def test_fractional_amount(self):
        self.check_invalid_amount("1.5")

    def test_negative_amount(self):
        self.check_invalid_amount("-1")

    def test_zero_amount(self):
        self.check_invalid_amount("0", "Enter a positive amount.")

    def test_ten_digits(self):
        self.check_invalid_amount("1234567890")

    def test_exit_immediately(self):
        self.run_session()


if __name__ == "__main__":
    unittest.main()
