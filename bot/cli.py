import argparse
from copy import error

from bot.orders import OrderManager
from bot.validator import validate_order
from bot.logging_config import logger


def run_cli():
    parser = argparse.ArgumentParser(
        description="Binance Futures Testnet Trading Bot"
    )

    parser.add_argument(
        "--symbol",
        required=True,
        help="Trading Symbol (Example: BTCUSDT)"
    )

    parser.add_argument(
        "--side",
        required=True,
        choices=["BUY", "SELL"],
        help="Order Side"
    )

    parser.add_argument(
        "--type",
        required=True,
        choices=["MARKET", "LIMIT"],
        help="Order Type"
    )

    parser.add_argument(
        "--quantity",
        required=True,
        type=float,
        help="Order Quantity"
    )

    parser.add_argument(
        "--price",
        type=float,
        help="Required only for LIMIT Orders"
    )

    args = parser.parse_args()

    try:

        validate_order(
            symbol=args.symbol,
            side=args.side,
            order_type=args.type,
            quantity=args.quantity,
            price=args.price,
        )

        order_manager = OrderManager()

        if args.type == "MARKET":

            response = order_manager.place_market_order(
                symbol=args.symbol,
                side=args.side,
                quantity=args.quantity,
            )

        else:

            response = order_manager.place_limit_order(
                symbol=args.symbol,
                side=args.side,
                quantity=args.quantity,
                price=args.price,
            )

        print("\n" + "=" * 60)
        print("           BINANCE FUTURES TESTNET")
        print("=" * 60)

        print(f"Order ID        : {response['orderId']}")
        print(f"Trading Pair    : {response['symbol']}")
        print(f"Side            : {response['side']}")
        print(f"Order Type      : {response['type']}")
        print(f"Status          : {response['status']}")
        print(f"Quantity        : {response['origQty']}")
        print(f"Executed Qty    : {response['executedQty']}")
        print(f"Price           : {response['price']}")
        print(f"Client Order ID : {response['clientOrderId']}")

        print("=" * 60)
        print("Order Process Completed Successfully")
        print("=" * 60)
    except Exception as error:

        logger.error(error)

        print("\nOrder Failed!")
        print(error)