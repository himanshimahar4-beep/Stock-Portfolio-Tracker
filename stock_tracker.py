# Stock Portfolio Tracker
# Beginner-friendly console application

STOCK_PRICES = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 400,
}


def get_quantity():
    """Ask the user for a valid positive quantity."""
    while True:
        quantity_text = input("Enter quantity: ").strip()

        try:
            quantity = int(quantity_text)

            if quantity > 0:
                return quantity

            print("Quantity must be a positive whole number.")
        except ValueError:
            print("Invalid quantity. Please enter a whole number.")


def collect_portfolio():
    """Collect stocks and quantities from the user."""
    portfolio = {}

    print("\nAvailable stocks:")
    for stock_name, price in STOCK_PRICES.items():
        print(f"- {stock_name}: ${price:.2f}")

    while True:
        stock_name = input("\nEnter stock name: ").strip().upper()

        if stock_name not in STOCK_PRICES:
            print("Invalid stock name. Please choose from the list above.")
            continue

        quantity = get_quantity()

        if stock_name in portfolio:
            portfolio[stock_name] += quantity
            print(f"Updated {stock_name}. Total quantity: {portfolio[stock_name]}")
        else:
            portfolio[stock_name] = quantity
            print(f"Added {stock_name} with quantity {quantity}.")

        choice = input("Add another stock? (yes/no): ").strip().lower()

        if choice not in ["yes", "y"]:
            break

    return portfolio


def display_and_save(portfolio):
    """Display the portfolio and save it to a CSV file."""
    print("\n" + "=" * 52)
    print("PORTFOLIO SUMMARY")
    print("=" * 52)

    if not portfolio:
        print("No stocks were added.")
        print("=" * 52)
        return

    grand_total = 0

    print(f"{'Stock':<12}{'Quantity':<12}{'Price':<12}{'Investment':<12}")
    print("-" * 52)

    with open("portfolio.csv", "w", newline="", encoding="utf-8") as file:
        file.write("Stock,Quantity,Price,Investment\n")

        for stock_name, quantity in portfolio.items():
            price = STOCK_PRICES[stock_name]
            investment = price * quantity
            grand_total += investment

            print(f"{stock_name:<12}{quantity:<12}${price:<11.2f}${investment:<11.2f}")
            file.write(f"{stock_name},{quantity},{price:.2f},{investment:.2f}\n")

        print("-" * 52)
        print(f"Grand Total Investment: ${grand_total:.2f}")
        print("=" * 52)

        file.write(f"Grand Total,,,{grand_total:.2f}\n")

    print("Portfolio saved successfully in portfolio.csv")


def main():
    print("=== Stock Portfolio Tracker ===")
    portfolio = collect_portfolio()
    display_and_save(portfolio)


if __name__ == "__main__":
    main()
