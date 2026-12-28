class Node:
    def __init__(self, value):
        """Store the value. A new node has no next and no prev yet."""
        # Write your code here
        self.value = value
        self.next = None
        self.prev = None
        


class DoublyLinkedList:
    def __init__(self, value):
        """Start the list with one node holding value."""
        # Write your code here
        new_node = Node(value)
        self.head = self.tail = new_node
        self.length = 1
        



my_doubly_linked_list = DoublyLinkedList(7)

print('Head:', my_doubly_linked_list.head.value)
print('Tail:', my_doubly_linked_list.tail.value)
print('Length:', my_doubly_linked_list.length)
print('Head and tail are the same node:', my_doubly_linked_list.head is my_doubly_linked_list.tail)
print('Head next:', my_doubly_linked_list.head.next)
print('Head prev:', my_doubly_linked_list.head.prev)



"""
    EXPECTED OUTPUT:
    ----------------
    Head: 7
    Tail: 7
    Length: 1
    Head and tail are the same node: True
    Head next: None
    Head prev: None

"""
