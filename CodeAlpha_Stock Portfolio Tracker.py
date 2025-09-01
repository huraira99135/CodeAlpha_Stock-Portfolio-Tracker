# ✅ TASK 2: Stock Portfolio Tracker
# ● Goal: Build a simple stock tracker that calculates total investment based on manually defined stock prices.
# ● Simplified Scope:
# ○ User inputs stock names and quantity.
# ○ Use a hardcoded dictionary to define stock prices (e.g., {"AAPL": 180, "TSLA": 250}).
# ○ Display total investment value and optionally save the result in a .txt or .csv file.
# ● Key Concepts Used: dictionary, input/output, basic arithmetic, file handling (optional).
Stock_name = input("Enter the Stock Name: ")
Stock_quantity = int(input("Enter the Stock Quantity: "))
Stock_price = {"AAPL": 180, "TSLA": 250}
Accumulate_Total_Investment = 0
# Total Investment
if Stock_name in Stock_price:
    Calculate_Value = Stock_quantity * Stock_price[Stock_name]
    Accumulate_Total_Investment += Calculate_Value
    print("Your total Investment is: $",Accumulate_Total_Investment)
else:
    print("Stock not found in price list")