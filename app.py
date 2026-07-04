import streamlit as st

from bot.orders import (
    place_market_order,
    place_limit_order
)

from bot.validators import validate_order

st.set_page_config(
    page_title="Binance Futures Testnet Bot",
    layout="centered"
)

st.title("📈 Binance Futures Testnet Trading Bot")

symbol = st.text_input(
    "Trading Symbol",
    value="BTCUSDT"
).upper()

side = st.selectbox(
    "Order Side",
    ["BUY", "SELL"]
)

order_type = st.selectbox(
    "Order Type",
    ["MARKET", "LIMIT"]
)

quantity = st.number_input(
    "Quantity",
    min_value=0.0,
    value=0.001,
    format="%.6f"
)

price = None

if order_type == "LIMIT":
    price = st.number_input(
        "Price",
        min_value=0.0,
        value=100000.0
    )

if st.button("Place Order"):
    try:
        validate_order(
            symbol,
            side,
            order_type,
            quantity,
            price
        )

        st.subheader("Order Request")

        st.write({
            "symbol": symbol,
            "side": side,
            "type": order_type,
            "quantity": quantity,
            "price": price
        })

        if order_type == "MARKET":
            response = place_market_order(
                symbol,
                side,
                quantity
            )

        else:
            response = place_limit_order(
                symbol,
                side,
                quantity,
                price
            )

        st.success("Order placed successfully!")

        st.subheader("Order Response")

        st.json({
            "orderId": response.get("orderId"),
            "status": response.get("status"),
            "executedQty": response.get("executedQty"),
            "avgPrice": response.get("avgPrice")
        })

    except Exception as e:
        st.error(str(e))