import pytest
from cart import ShoppingCart, ItemNotFoundError

# -- FIXTURE --
@pytest.fixture
def empty_cart():
    """Returns a brand new, empty ShoppingCart instance."""
    return ShoppingCart()

# -- TESTS --

# The 'empty_cart' argument automatically triggers the fixture above
def test_add_new_item(empty_cart):
    empty_cart.add_item("Laptop", 1)
    
    assert "Laptop" in empty_cart.items
    assert empty_cart.items["Laptop"] == 1
    assert empty_cart.get_total_items() == 1

def test_add_existing_item(empty_cart):
    empty_cart.add_item("Mouse", 1)
    empty_cart.add_item("Mouse", 2)  # Adding more of the same item
    
    assert empty_cart.items["Mouse"] == 3
    assert empty_cart.get_total_items() == 3

def test_remove_item(empty_cart):
    empty_cart.add_item("Keyboard", 1)
    empty_cart.remove_item("Keyboard")
    
    assert "Keyboard" not in empty_cart.items
    assert empty_cart.get_total_items() == 0

def test_remove_item_raises_exception(empty_cart):
    # Verify that trying to remove a non-existent item raises our custom error
    with pytest.raises(ItemNotFoundError):
        empty_cart.remove_item("Monitor")