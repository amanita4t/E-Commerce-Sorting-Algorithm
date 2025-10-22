from products import PRODUCTS

def sort_products(products, key, order = 'asc'):
    # Sort products by a given key using the bubble sort algorithm.
    n = len(products) 
    reverse = (order == 'desc')
    
    # Outer loop for each pass through the list
    for i in range(n):
        # Inner loop compares each adjacent pair pair 
        for j in range(0, n- i -1):
            a, b = products[j][key], products[j + 1][key]

            # Swap based on the order type: ascending or descending
            if (not reverse and a > b) or (reverse and a < b):
                products[j], products[j + 1] = products[j + 1], products[j]
    
    return products   # Returns the sorted list

# Run directly to see simple output
if __name__ == '__main__':
    print("Sorted by price ascending:")

    # Call sorting functions using a copy to avoid modifying the original data
    sorted_list = sort_products(PRODUCTS.copy(), 'price', 'asc')

    # Disply sorted results
    for p in sorted_list:
        print(p)
