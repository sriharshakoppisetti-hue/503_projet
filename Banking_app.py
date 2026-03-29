import streamlit as st

# -------------------------------
# Your Business Logic (Modified)
# -------------------------------
class BankApplication:
    bank_name = 'SBI'

    def __init__(self, name, account_number, age, mobile_number, balance):
        self.name = name
        self.account_number = account_number
        self.age = age
        self.mobile_number = mobile_number
        self.balance = balance

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            return f"Transaction successful! Collected: {amount}"
        else:
            return "Insufficient Balance"

    def deposit(self, amount):
        self.balance += amount
        return f"Deposited successfully! Total balance: {self.balance}"

    def update_mob_number(self, new_num):
        self.mobile_number = new_num
        return f"Mobile number updated: {self.mobile_number}"

    def check_balance(self):
        return f"Total Balance: {self.balance}"


# -------------------------------
# Streamlit UI
# -------------------------------
st.title("🏦 Bank Application")

# Initialize session state
if "account" not in st.session_state:
    st.session_state.account = None

# -------------------------------
# Create Account
# -------------------------------
st.header("Create Account")

name = st.text_input("Enter Name")
account_number = st.text_input("Enter Account Number")
age = st.number_input("Enter Age", min_value=1)
mobile = st.text_input("Enter Mobile Number")
balance = st.number_input("Enter Initial Balance", min_value=0)

if st.button("Create Account"):
    st.session_state.account = BankApplication(
        name, account_number, age, mobile, balance
    )
    st.success("Account created successfully!")

# -------------------------------
# If account exists
# -------------------------------
if st.session_state.account:
    acc = st.session_state.account

    st.header("Bank Operations")

    option = st.selectbox(
        "Choose Operation",
        ["Deposit", "Withdraw", "Check Balance", "Update Mobile"]
    )

    # Deposit
    if option == "Deposit":
        amount = st.number_input("Enter amount to deposit", min_value=0)
        if st.button("Deposit"):
            result = acc.deposit(amount)
            st.success(result)

    # Withdraw
    elif option == "Withdraw":
        amount = st.number_input("Enter amount to withdraw", min_value=0)
        if st.button("Withdraw"):
            result = acc.withdraw(amount)
            if "successful" in result:
                st.success(result)
            else:
                st.error(result)

    # Check Balance
    elif option == "Check Balance":
        if st.button("Check"):
            st.info(acc.check_balance())

    # Update Mobile
    elif option == "Update Mobile":
        new_mobile = st.text_input("Enter new mobile number")
        if st.button("Update"):
            result = acc.update_mob_number(new_mobile)
            st.success(result)