
#function to calculate the sales revenur that takes in one argument of the list.
def calculate_total_sales(sales_data):
    total = 0  # we initialize the total as zero because we will be using a forloop to calculate the total.

    # loop through each item in the list getting the item price and the item quantity multiplying the two in each iteration incrementing the total with each multiplication operation
    for item in sales_data:
        total = total + (item["price"] * item["quantity"])

    return total # we return the total 

  
# we get the store sales and assign them to a variable
store_sales = [
    {"item": "Pen", "price": 20, "quantity": 3},
    {"item": "Book", "price": 200, "quantity": 2},
    {"item": "Bag", "price": 800, "quantity": 1}
]

# we call the function, input the list as the argument and print the total revenue that the function returns
total_revenue = calculate_total_sales(store_sales)
print("Total Revenue:", total_revenue)