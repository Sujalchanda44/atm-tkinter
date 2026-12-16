# Automated ATM Transaction Simulator

A small Tkinter desktop app for practising Python loops and nested conditions. Each session starts with Rs. 1,000. Use **Deposit**, **Withdraw**, **Check balance** or **Exit** to operate the simulator.

## Run the app

Use Python 3 with Tkinter in a desktop session. The app and tests use the Python standard library. To check that Tkinter is installed, run `python -m tkinter` and close the demo window.

```sh
git clone https://github.com/Sujalchanda44/atm-tkinter.git
cd atm-tkinter
python atm_tkinter.py
```

Enter a positive amount in whole rupees using up to nine digits. Deposit 500 and then withdraw 300 to see a balance of Rs. 1,200. A withdrawal of 1,300 displays an insufficient balance message. Use **Check balance** to confirm that the account still holds Rs. 1,200. Closing the window ends the session.

## Run the tests

From the project folder, run the following command with a graphical display available.

```sh
python -m unittest discover -s tests -v
```

Each test starts a fresh, hidden Tkinter window and uses the application's own buttons. The 13 cases cover balance enquiries, successful transactions, invalid amounts, withdrawals at and above the available balance, and Exit. A successful run ends with `OK`.

## Files

| Path | Purpose |
| --- | --- |
| `atm_tkinter.py` | Application window, transaction loop and balance updates |
| `tests/test_atm.py` | Automated interface tests using Python's unittest module |
| `Create GitHub repo` | Direct link to this repository |
| `README.md` | Setup, worked example and test instructions |
| `.gitignore` | Excludes generated Python files and local virtual environments |
