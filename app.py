import streamlit as st
from bot.client import get_binance_client
from bot.orders import place_order
from bot.validators import validate_order_input

st.set_page_config(page_title="Binance Testnet Bot", page_icon="📈", layout="centered")

st.title("📈 Binance Futures Trading Bot")
st.markdown("Place simulated orders on the Binance Futures Testnet.")

# UI Form
with st.form("order_form"):
    col1, col2 = st.columns(2)
    
    with col1:
        symbol = st.text_input("Symbol (e.g., BTCUSDT)", value="BTCUSDT").upper()
        side = st.selectbox("Side", ["BUY", "SELL"])
        quantity = st.number_input("Quantity", min_value=0.001, format="%.3f", step=0.01)
        
    with col2:
        order_type = st.selectbox("Order Type", ["MARKET", "LIMIT", "STOP_MARKET"])
        price = st.number_input("Price (For LIMIT orders)", min_value=0.0, format="%.2f", step=10.0)
        stop_price = st.number_input("Stop Price (For STOP_MARKET)", min_value=0.0, format="%.2f", step=10.0)

    submitted = st.form_submit_button("Submit Order")

# Execution Logic
if submitted:
    # Convert 0.0 values back to None for the backend validation
    price_val = price if price > 0 else None
    stop_price_val = stop_price if stop_price > 0 else None

    try:
        # Validate inputs
        validate_order_input(symbol, side, order_type, quantity, price_val, stop_price_val)
        
        with st.spinner("Connecting to Binance Testnet..."):
            client = get_binance_client()
            response = place_order(client, symbol, side, order_type, quantity, price_val, stop_price_val)
            
        st.success(f"Order Successful! Order ID: {response.get('orderId')}")
        st.json(response) # Prints the full JSON payload nicely
        
    except ValueError as ve:
        st.warning(f"Validation Error: {ve}")
    except Exception as e:
        st.error(f"API Error: {e}")