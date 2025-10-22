# Ecommerce Product Sorter
This project implements a simple bubble sort algorithm to sort e-commerce product data.

## Overview 

The program sorts a list of e-commerce products based on selected attributes- such as price, name, or rating using a bubble sort approach. 

## Project structure

- products.py     # Contains sample product data
- sorter.py       # Implements the bubble sort algorithm
- test_sorter.py  # Contains automated test cases
- README.md       # Documentation and instruction

## How to run the program

1. Clone or download the project folder.
2. Make sure Python 3 is installed on your device
3. Open the project directory in your terminal

Run the main sorter to see output:

```bash
python sorter.py
```
Run the test suite to verify sorting correctness:

``` bash
python test_sorter.py
```

## How the sorting works?

The algorighm uses buble sorting, a simple comparison-based sorting technique.

### Algorithm Explanation
    - Bubble sort works by repeatedly comparing adjacent elements.
    - If the element are in the wrong order, they are swapped
    - Each pass moves the largest (or smallest) item to its correct position.
    - The process repeats untill no more swaps are needed.

    Example
    Suppose you have this prices:
    [25, 5, 15]
    
    - Compare 25 and 5 -> swap -> [5, 25, 15]
    - Compare 25 and 15 -> swap -> [2, 15, 25]
    - Now the list is sorted.


## Function Discription

```python 
def sort_products(products,key, order='asc'):
    #Sort product by a given key using the bubble sort algorithm.
```
Parameters:

- Products: list of product dictionaries
- key: the field name to sort by (e.g, 'price', 'name', 'rating')
- order: "asc" for ascending or "desc" for descending.

Returns:

- A new sorted list of product dictionaries.


## Testing 

Each test check sorting by a specific attribute:

- testing_price() = sorts by price ascending.
- testing_name() = sorts alphabetically by product name.
- test_rating() = sorts by rating descending.

All tests confirm that the output matches the expected order

Run tests;

```bash
python test_sorter.py
```
If all pass, you will see:

Test 1 passed
Test 2 passed
Test 3 passed
All tests passed

## Summary

This solution:

- Uses manual bubble sort
- Includes testing and validation.
- Is easy to undrstand and extend.