import streamlit as st

menu = {
    "pizza": 200,
    "burger": 120,
    "pasta": 180,
    "sandwich": 100
}

st.title("🍔 AI Food Ordering Agent")

if "cart" not in st.session_state:
    st.session_state.cart = []

st.subheader("Menu")

for item, price in menu.items():
    st.write(f"{item.title()} - ₹{price}")

food = st.selectbox("Select Food Item", list(menu.keys()))
quantity = st.number_input("Quantity", min_value=1, step=1)

if st.button("Add to Cart"):
    cost = menu[food] * quantity
    st.session_state.cart.append((food, quantity, cost))
    st.success("Item Added Successfully")

if st.button("View Bill"):
    st.subheader("Final Bill")

    total = 0

    for item in st.session_state.cart:
        st.write(f"{item[0]} x {item[1]} = ₹{item[2]}")
        total += item[2]

    gst = total * 0.05
    final_amount = total + gst

    st.write(f"Total Amount = ₹{total}")
    st.write(f"GST (5%) = ₹{gst}")
    st.write(f"Final Amount = ₹{final_amount}")