import argparse
from bot.validators import validate_order
from bot.orders import place_market_order, place_limit_order


def main():
    parser = argparse.ArgumentParser(
        description="Binance Futures Testnet Trading Bot"
    )

    parser.add_argument(
        "--symbol",
        required=True,
        help="Trading pair symbol (example: BTCUSDT)"
    )

    parser.add_argument(
        "--side",
        required=True,
        choices=["BUY", "SELL"],
        help="Order side"
    )

    parser.add_argument(
        "--type",
        required=True,
        choices=["MARKET", "LIMIT"],
        help="Order type"
    )

    parser.add_argument(
        "--quantity",
        required=True,
        type=float,
        help="Order quantity"
    )

    parser.add_argument(
        "--price",
        type=float,
        help="Price for LIMIT orders"
    )

    args = parser.parse_args()

    try:
        # Validate user input
        validate_order(
            args.symbol,
            args.side,
            args.type,
            args.quantity,
            args.price
        )

        print("\n========== ORDER REQUEST ==========")
        print(f"Symbol   : {args.symbol}")
        print(f"Side     : {args.side}")
        print(f"Type     : {args.type}")
        print(f"Quantity : {args.quantity}")

        if args.type == "LIMIT":
            print(f"Price    : {args.price}")

        print("===================================\n")

        # Place order
        if args.type == "MARKET":
            response = place_market_order(
                args.symbol,
                args.side,
                args.quantity
            )

        else:
            response = place_limit_order(
                args.symbol,
                args.side,
                args.quantity,
                args.price
            )

        print("========== ORDER RESPONSE ==========")
        print(f"Order ID     : {response.get('orderId')}")
        print(f"Status       : {response.get('status')}")
        print(f"Executed Qty : {response.get('executedQty')}")

        avg_price = (
            response.get("avgPrice")
            or response.get("price")
            or "N/A"
        )

        print(f"Average Price: {avg_price}")
        print("====================================")

        print("\n✅ Order placed successfully.")

    except ValueError as e:
        print(f"\nValidation Error: {e}")

    except Exception as e:
        print(f"\nOrder Failed: {e}")


if __name__ == "__main__":
    main()