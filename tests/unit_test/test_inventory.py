import pytest
from src.vanerns_vanner.inventory import Inventory
from src.vanerns_vanner.item import Item


@pytest.fixture
def inventory():
    return Inventory()

@pytest.fixture
def mock_item(mocker):
    return mocker.Mock(spec=Item)

@pytest.fixture
def item_data():
    return ("Hiking rope", 100, 200)

# test to add_item--creates item objects
def test_add_item(mocker, inventory, mock_item, item_data):
    name, rent_price, amount = item_data

    mocker.patch("src.vanerns_vanner.inventory.Item", mock_item)

    inventory.add_item(name, rent_price, amount)
    
    mock_item.assert_called_with(name, rent_price, amount)
    assert mock_item.call_count == 1


# test to add_item--stores item objects
def test_add_item__stores_item_object(mocker, inventory, mock_item):
    mocker.patch("src.vanerns_vanner.inventory.Item", mock_item)

    inventory.add_item("Wetsuit", 200, 5)

    stored = inventory.items["Wetsuit"]
    assert stored is mock_item.return_value

# test to verify item is available to rent
def test_rent_item__item_is_available(inventory, mock_item, item_data):
    name, rent_price, amount = item_data

    # Arrange: store the mock item in inventory
    mock_item.amount = amount
    inventory.items[name] = mock_item

    # Act: rent the item
    inventory.rent_item(name)

    # Assert: amount should decrease by 1
    assert mock_item.amount == amount - 1

# test to verify the rent amount
def test_get_amount__returns_current_amount(inventory, mock_item, item_data):
    name, rent_price, amount = item_data

    # Arrange: store the mock item in inventory
    mock_item.amount = amount
    inventory.items[name] = mock_item

    # Act
    result = inventory.get_amount(name)

    # Assert
    assert result == amount
