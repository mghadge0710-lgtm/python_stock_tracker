def stock_tracker():
    print("📈 Welcome to the Stock Portfolio Tracker!")

    stock_prices = {
        "AAPL": 180,
        "TSLA": 250,
        "GOOGL": 2800,
        "INFY": 1500,
        "TCS": 3200
    }

    # Show available stocks
    print("\nAvailable stocks with prices:")
    for stock, price in stock_prices.items():
        print(f"{stock:<6} - ₹{price:,}")

    portfolio = {}
    while True:
        stock = input("\nEnter stock symbol to add (or 'remove <symbol>', or 'done' to finish): ").upper().strip()

        if stock == 'DONE':
            break

        # Remove stock command
        if stock.startswith("REMOVE "):
            to_remove = stock.split("REMOVE ")[-1].strip()
            if to_remove in portfolio:
                del portfolio[to_remove]
                print(f"❌ Removed {to_remove} from portfolio.")
            else:
                print("⚠️ Stock not in portfolio.")
            continue

        # Validate stock entry
        if stock not in stock_prices:
            print("⚠️ Stock not found! Please choose from the available ones.")
            continue

        try:
            qty = int(input(f"Enter quantity for {stock}: "))
            if qty <= 0:
                print("⚠️ Quantity must be positive.")
                continue
            portfolio[stock] = portfolio.get(stock, 0) + qty
            print(f"✅ Added {qty} shares of {stock}.")
        except ValueError:
            print("⚠️ Invalid number. Try again.")

    print("\n🧾 Your Portfolio Summary:")

    if not portfolio:
        print("⚠️ No stocks added to portfolio.")
        return

    total = 0
    with open("portfolio_summary.txt", "w", encoding="utf-8") as file:
        # Header
        file.write(f"{'Stock':<8}{'Qty':<8}{'Price':<12}{'Total':<12}\n")

        for stock, qty in portfolio.items():
            price = stock_prices[stock]
            subtotal = qty * price
            total += subtotal
            print(f"{stock:<6} x {qty:<4} @ ₹{price:,} = ₹{subtotal:,}")
            file.write(f"{stock:<8}{qty:<8}{price:<12}{subtotal:<12}\n")

        print(f"\n💰 Total Investment: ₹{total:,}")
        file.write(f"\nTotal Investment: ₹{total}")

    print("📄 Portfolio saved to 'portfolio_summary.txt'")


# Run tracker
if __name__ == "__main__":
    stock_tracker()
