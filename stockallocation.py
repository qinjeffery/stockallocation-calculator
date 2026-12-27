def calculate_allocations(total_investment):
    while True:
        allocation_percentages = {}

        # Get stock allocation percentages from user
        while True:
            ticker = input("Enter stock or type 'done': ").strip().upper()
            if ticker == "DONE":
                break
            if ticker in allocation_percentages:
                print(f"Allocation for {ticker} already entered. Please enter a different stock.")
                continue

            try:
                percent = float(input(f"Enter allocation percentage for {ticker}: "))
            except ValueError:
                print("Invalid input. Please enter a number.")
                continue

            if percent < 0 or percent > 100:
                print("Allocation percentage must be between 0 and 100.")
                continue

            allocation_percentages[ticker] = percent

        # Check that the total allocation percentages equal 100%
        if round(sum(allocation_percentages.values()), 4) == 100:
            break
        else:
            print("Error: Total allocation percentages must equal 100%. Please re-enter allocations.")


    # Calculate allocation amounts based on percentages
    allocation_amounts = {}
    for ticker, percent in allocation_percentages.items():
         allocation_amounts[ticker] = total_investment * (percent / 100)

    return allocation_amounts

# Ask for total investment
while True:
    try:
        total_investment = float(input("Enter total investment amount: $"))
    except ValueError:
        print("Invalid input. Please enter a number.")
        continue

    if total_investment <= 0:
        print("Investment amount must be greater than zero. Please try again.")
        continue

    break

#Calculate allocations
results = calculate_allocations(total_investment)

# Display allocations
print("\n--- Final Allocations ---\n")
print(f"Total Investment: ${total_investment:.2f}\n")
for ticker, amount in results.items():
    print(f"{ticker}: ${amount:.2f}")