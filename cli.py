import argparse

from binance.exceptions import BinanceAPIException

from bot.orders import (
    place_market_order,
    place_limit_order
)

from bot.validators import validate_order


def main():

    parser = argparse.ArgumentParser(
        description="Binance Futures Testnet Trading Bot"
    )

    parser.add_argument("--symbol", required=True)
    parser.add_argument("--side", required=True)
    parser.add_argument("--type", required=True)
    parser.add_argument("--quantity", required=True, type=float)
    parser.add_argument("--price", type=float)

    args = parser.parse_args()

    try:

        validate_order(
            args.symbol,
            args.side,
            args.type,
            args.quantity,
            args.price
        )

        print("\n======================")
        print("ORDER SUMMARY")
        print("======================")
        print(f"Symbol   : {args.symbol}")
        print(f"Side     : {args.side}")
        print(f"Type     : {args.type}")
        print(f"Quantity : {args.quantity}")

        if args.price:
            print(f"Price    : {args.price}")

        print("======================\n")

        if args.type.upper() == "MARKET":

            response = place_market_order(
                args.symbol,
                args.side.upper(),
                args.quantity
            )

        else:

            response = place_limit_order(
                args.symbol,
                args.side.upper(),
                args.quantity,
                args.price
            )

        print("ORDER SUCCESSFUL\n")

        print("Order ID:", response.get("orderId"))
        print("Status:", response.get("status"))
        print("Executed Qty:", response.get("executedQty"))

    except ValueError as e:

        print(f"Validation Error: {e}")

    except BinanceAPIException as e:

        print(f"Binance API Error: {e}")

    except Exception as e:

        print(f"Unexpected Error: {e}")


if __name__ == "__main__":
    main()
