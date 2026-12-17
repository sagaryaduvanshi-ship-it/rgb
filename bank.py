
import streamlit as st

# Page configuration
st.set_page_config(
    page_title="Sagar Bank",
    page_icon="🏦",
    layout="centered"
)

# Initialize balance
if "passe" not in st.session_state:
    st.session_state.passe = 0

if "action" not in st.session_state:
    st.session_state.action = None

# Bank heading
st.title("🏦 Bank of Baroda")
st.subheader("Welcome to Sagar Bank")

st.divider()

# Show balance
if st.button("Check Balance"):
    st.info(f"Your current balance is ₹{st.session_state.passe}")

st.divider()

# Deposit and withdrawal buttons
col1, col2 = st.columns(2)

with col1:
    if st.button("Deposit", use_container_width=True):
        st.session_state.action = "dip"

with col2:
    if st.button("Withdraw", use_container_width=True):
        st.session_state.action = "with"

# Amount input
if st.session_state.action == "dip":

    st.subheader("Deposit Amount")

    amount = st.number_input(
        "Enter deposit amount",
        min_value=0,
        step=1
    )

    if st.button("Confirm Deposit"):
        if amount > 0:
            st.session_state.passe += amount
            st.success(f"₹{amount} deposited successfully!")
            st.session_state.action = None
            st.rerun()
        else:
            st.warning("Enter a valid amount.")

elif st.session_state.action == "with":

    st.subheader("Withdrawal Amount")

    amount = st.number_input(
        "Enter withdrawal amount",
        min_value=0,
        step=1
    )

    if st.button("Confirm Withdrawal"):
        if amount <= 0:
            st.warning("Enter a valid amount.")

        elif amount <= st.session_state.passe:
            st.session_state.passe -= amount
            st.success(f"₹{amount} withdrawn successfully!")
            st.session_state.action = None
            st.rerun()

        else:
            st.error("Insufficient balance!")

st.divider()

# Display current balance
st.metric(
    label="Available Balance",
    value=f"₹{st.session_state.passe}"
)
