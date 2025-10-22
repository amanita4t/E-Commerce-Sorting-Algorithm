from products import PRODUCTS
from sorter import sort_products

def ids(arr):
    # Helper function to return list of products IDs for easier comparison.
    return [p['id'] for p in arr]

def test_price():
    # Test sorting by price in ascending order.
    got = ids(sort_products(PRODUCTS.copy(), 'price', 'asc'))
    exp = ['p03', 'p02', 'p12', 'p09', 'p01', 'p11', 'p07', 'p04', 'p08', 'p10', 'p05', 'p06']
    assert got == exp; print('Test 1 passed')

def test_name():
    # Test sorting by name alphabetically.
    got = ids(sort_products(PRODUCTS.copy(), 'name', 'asc'))
    exp = ['p01', 'p11', 'p02', 'p12', 'p04', 'p05', 'p07', 'p03', 'p09', 'p10', 'p08', 'p06']
    assert got == exp; print('Test 2 passed')

def test_rating():
    # Test sorting by rating in descending order.
    got = ids(sort_products(PRODUCTS.copy(), 'rating', 'desc'))
    exp = ['p10', 'p03', 'p07', 'p04', 'p01', 'p11', 'p05', 'p08', 'p06', 'p02', 'p12', 'p09']
    assert got == exp; print('Test 3 passed')

#Run all tests when file is excuted directly
if __name__ == '__main__':
    test_price(); test_name(); test_rating(); print('All tests passed.')