import argparse
from rich.console import Console
from rich.table import Table

from bot.client import BinanceFuturesClient
from bot.orders import OrderManager
from bot.validators import (
    validate_side,
    validate_order_type,
    validate_quantity,
)

console = Console()


def main():
    parser = argparse.ArgumentParser(
        description="Binance Futures Testnet Trading Bot"
    )

    parser.add_argument(
        "--symbol",
        required=True,
        help="Trading pair symbol (e.g. BTCUSDT)"
    )

    parser.add_argument(
        "--side",
        required=True,
        help="BUY or SELL"
    )

    parser.add_argument(
        "--type",
        required=True,
        help="MARKET or LIMIT"
    )

    parser.add_argument(
        "--quantity",
        type=float,
        required=True,
        help="Order quantity"
    )

    parser.add_argument(
        "--price",
        type=float,
        help="Price required for LIMIT orders"
    )

    args = parser.parse_args()

    try:
        # Validations
        validate_side(args.side.upper())
        validate_order_type(args.type.upper())
        validate_quantity(args.quantity)

        if args.type.upper() == "LIMIT" and args.price is None:
            raise ValueError(
                "Price is required for LIMIT orders"
            )

        console.print(
            "\n[bold cyan]Connecting to Binance Futures Testnet...[/bold cyan]"
        )

        client = BinanceFuturesClient()
        manager = OrderManager(client)

        console.print(
            "\n[bold yellow]Placing Order...[/bold yellow]"
        )

        response = manager.place_order(
            symbol=args.symbol,
            side=args.side,
            order_type=args.type,
            quantity=args.quantity,
            price=args.price
        )

        # Success Output
        console.print(
            "\n[bold green]Order Placed Successfully![/bold green]"
        )

        table = Table(title="Order Details")

        table.add_column("Field", style="cyan")
        table.add_column("Value", style="green")

        table.add_row("Order ID", str(response.get("orderId")))
        table.add_row("Symbol", str(response.get("symbol")))
        table.add_row("Side", str(response.get("side")))
        table.add_row("Order Type", str(response.get("type")))
        table.add_row("Status", str(response.get("status")))
        table.add_row("Executed Qty", str(response.get("executedQty")))
        table.add_row("Price", str(response.get("price")))

        console.print(table)

    except Exception as e:
        console.print(
            f"\n[bold red]Error:[/bold red] {e}"
        )


if __name__ == "__main__":
    main()