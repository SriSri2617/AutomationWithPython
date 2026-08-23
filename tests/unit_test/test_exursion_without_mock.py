from src.vanerns_vanner.excursion_without_mock import Excursion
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
def test_register_item_rented():
    ex = Excursion()
    ex.add_member("Julia")
    ex.register_item_rented("Julia", "Tent")
    assert ex.items_rented["Julia"] == ["Tent"]


# test to register a returned rented item
def test_register_item_returned():
    ex = Excursion()
    ex.add_member("Julia")
    ex.register_item_returned("Julia", "Tent")
    assert ex.items_returned["Julia"] == ["Tent"]


# test to def test_get_all_who_has_not_returned_items_all_returned():
def test_get_all_who_has_not_returned_items_all_returned():
    ex = Excursion()
    ex.add_member("Julia")
    ex.register_item_rented("Julia", "Tent")
    ex.register_item_returned("Julia", "Tent")

    assert ex.get_all_who_has_not_returned_items() == []


# test to get_all_who_has_not_returned_items
def test_get_all_who_has_not_returned_items_not_returned():
    ex = Excursion()
    ex.add_member("Julia")
    ex.register_item_rented("Julia", "Tent")

    assert ex.get_all_who_has_not_returned_items() == ["Julia"]
