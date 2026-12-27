def calculate_allocations(total_investment):
    allocation_percentages = {}
    while True:
        ticker = str(input("Enter stock or type 'done': ")).upper()
        if ticker == "DONE":
            break
        percent = float(input(f"Enter allocation percentage for {ticker}: "))
        if not 0 < percent <= 100:
            print("Invalid percentage. Please enter a number between 1 and 100.")
            continue
        else:
            allocation_percentages[ticker] = percent

    # Validate that the total allocation percentages equal 100%
    if round(sum(allocation_percentages.values())) != 100:
        print("Error: Total allocation percentages must equal 100%. Please re-enter allocations.")
        return calculate_allocations(total_investment)

    # Calculate allocation amounts based on percentages
    allocation_amounts = {}
    for ticker, percent in allocation_percentages.items():
         allocation_amounts[ticker] = total_investment * (percent / 100)

    return allocation_amounts

# Ask for total investment
total_investment = float(input("Enter total investment amount: $"))

#Calculate allocations
results = calculate_allocations(total_investment)

# Display allocations
print("\n--- Final Allocations ---\n")
print(f"Total Investment: ${total_investment:.2f}\n")
for ticker, amount in results.items():
    print(f"{ticker}: ${amount:.2f}")