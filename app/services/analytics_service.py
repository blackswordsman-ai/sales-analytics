import numpy as np 

from app.utils.numpy_helper import (
    create_sales_array,
    get_top_sales
)

# Main analytics function
def calculate_analytics(data):

   

    # Create NumPy array
    sales_array = create_sales_array(data)
    print("Sales Array:", sales_array)

    # Analytics calculations
    analytics = {

        # Sum of all sales
        "total_sales": float(np.sum(sales_array)),

        # Average sale
        "average_sales": float(np.mean(sales_array)),

        # Highest sale
        "highest_sale": float(np.max(sales_array)),

        # Lowest sale
        "lowest_sale": float(np.min(sales_array)),

        # Shape of array
        "array_shape": sales_array.shape,

        # Top 3 sales
        "top_sales": get_top_sales(sales_array).tolist()
    }

    return analytics