class Excursion:
    def __init__(self):
        self.members = []                     # list of member names
        self.items_rented = {}                # { member_name: [item1, item2] }
        self.items_returned = {}              # { member_name: [item1, item2] }

    def get_members(self):
        # Returns the list of member names
        return self.members

    def add_member(self, name):
        # Adds a member only if they are not already in the list
        if name not in self.members:
            self.members.append(name)

    def remove_member(self, name):
        # Removes a member only if they exist in the list
        if name in self.members:
            self.members.remove(name)

    def register_item_rented(self, member_name, item_name):
        # If the member has not rented anything before, create an empty list for them
        if member_name not in self.items_rented:
            self.items_rented[member_name] = []

        # Add the rented item to the member's list
        self.items_rented[member_name].append(item_name)

    def register_item_returned(self, member_name, item_name):
        # If the member has not returned anything before, create an empty list for them
        if member_name not in self.items_returned:
            self.items_returned[member_name] = []

        # Add the returned item to the member's list
        self.items_returned[member_name].append(item_name)

    def get_all_who_has_not_returned_items(self):
        # This will store names of members who still have items not returned
        not_returned = []

        # Go through each member who rented items
        for member, rented_items in self.items_rented.items():

            # Get the list of items they returned (or empty list if none)
            returned_items = self.items_returned.get(member, [])

            # Check each rented item
            for item in rented_items:
                # If any rented item is NOT in returned list, the member still has items to return
                if item not in returned_items:
                    not_returned.append(member)
                    break               # No need to check more items for this member

        return not_returned