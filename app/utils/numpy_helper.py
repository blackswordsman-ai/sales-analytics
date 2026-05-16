import numpy as np

# Convert sales list into NumPy array
def create_sales_array(data):

    sales_values = []

    # Loop through all items
    for item in data:
        

        # Calculate total sale
        total = item["price"] * item["quantity"]

        sales_values.append(total)

    # Convert Python list to NumPy array
    sales_array = np.array(sales_values)

    return sales_array


# Demonstrate slicing
def get_top_sales(sales_array):

    # Sort ascending
    sorted_sales = np.sort(sales_array)

    # Get last 3 values
    top_sales = sorted_sales[-3:]

    return top_sales