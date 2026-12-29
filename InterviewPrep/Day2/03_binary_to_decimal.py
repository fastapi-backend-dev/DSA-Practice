"""
LL: Binary to Decimal ( ** LeetCode 1290 ** )
Write binary_to_decimal().
Each node holds one bit, 0 or 1, and the list reads like a binary number from head to tail.
Return that number as a regular int, so 1 -> 0 -> 1 returns 5.

The head is the biggest bit, and the last node is the ones place, so 1 -> 1 -> 0 is 6, not 3.
Leading zeros don't change the value. An empty list returns 0.

This list has no length, and you don't need one. Go through it once from the head,
without copying the bits into a string or a Python list, and leave the list as it is.

This is LeetCode 1290, Convert Binary Number in a Linked List to Integer. Here the list can also be empty.
"""
class Node:
    def __init__(self, value):
        self.value = value
        self.next = None


class LinkedList:
    def __init__(self, value):
        new_node = Node(value)
        self.head = new_node

    def binary_to_decimal(self):
        """Return the number the bits in the list make, as an int.

        An empty list returns 0.
        """
        # Write your code here
        current = self.head
        result = 0
        while current:
            result = 2 * result + current.value
            current = current.next
        return result
        

    def append(self, value):
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
        else:
            current = self.head
            while current.next is not None:
                current = current.next
            current.next = new_node

# 1 -> 1 -> 0   (binary 110)
my_linked_list = LinkedList(1)
my_linked_list.append(1)
my_linked_list.append(0)

print( my_linked_list.binary_to_decimal() )


# 1 -> 1 -> 0 -> 1   (binary 1101)
my_linked_list = LinkedList(1)
my_linked_list.append(1)
my_linked_list.append(0)
my_linked_list.append(1)

print( my_linked_list.binary_to_decimal() )

print(
"""
    EXPECTED OUTPUT:
    ----------------
    6
    13

"""
)
