from src.vanerns_vanner.excursion import Excursion
from src.vanerns_vanner.item import Item


# test to add a member
def test_add_member():
    ex = Excursion()
    ex.add_member("Julia")
    assert ex.get_members() == ["Julia"]


# test to remove a member
def test_remove_member():
    ex = Excursion()
    ex.add_member("Julia")
    ex.remove_member("Julia")
    assert ex.get_members() == []


#test to register a rented item
def test_register_item_rented__creates_item(mocker):
    mock_item = mocker.Mock()
    mocker.patch("src.vanerns_vanner.excursion.Item", mock_item)

    ex = Excursion()
    ex.add_member("Julia")

    ex.register_item_rented("Julia", "Tent", 50, 1)

    mock_item.assert_called_with("Tent", 50, 1)


# test to get_all_who_has_not_returned_items
def test_get_all_who_has_not_returned_items__uses_item_name(mocker):
    ex = Excursion()
    ex.add_member("Julia")

    # Create mocked Item objects
    rented_item = mocker.Mock()
    rented_item.name = "Tent"

    returned_item = mocker.Mock()
    returned_item.name = "Rope"

    ex.items_rented["Julia"] = [rented_item]
    ex.items_returned["Julia"] = [returned_item]

    assert ex.get_all_who_has_not_returned_items() == ["Julia"]
