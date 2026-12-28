class Node:
    def __init__(self, value):
        self.value = value
        self.next = None
        self.prev = None
        

class DoublyLinkedList:
    def __init__(self, value):
        new_node = Node(value)
        self.head = new_node
        self.tail = new_node
        self.length = 1

    def prepend(self, value):
        """Add a node holding value to the front of the list.

        Return True.
        """
        # Write your code here
        new_node = Node(value)
        if self.length == 0:
            self.head = self.tail = new_node
        else:
            new_node.next = self.head
            self.head.prev = new_node
            self.head = new_node
        self.length += 1
        return True
        

    def print_list(self):
        values = []
        temp = self.head

        while temp is not None:
            values.append(str(temp.value))
            temp = temp.next

        print(" <-> ".join(values) if values else "empty list")
        
    def append(self, value):
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            new_node.prev = self.tail
            self.tail = new_node
        self.length += 1
        return True

    def pop(self):
        if self.length == 0:
            return None
        temp = self.tail
        if self.length == 1:
            self.head = None
            self.tail = None 
        else:       
            self.tail = self.tail.prev
            self.tail.next = None
            temp.prev = None
        self.length -= 1
        return temp

my_doubly_linked_list = DoublyLinkedList(2)
my_doubly_linked_list.append(3)

print('Prepend 1 returns:', my_doubly_linked_list.prepend(1))
print('Head:', my_doubly_linked_list.head.value)
print("Node 2's prev:", my_doubly_linked_list.head.next.prev.value)
print('Tail:', my_doubly_linked_list.tail.value)
print('Length:', my_doubly_linked_list.length)
my_doubly_linked_list.print_list()

empty_list = DoublyLinkedList(1)
empty_list.pop()
print('Prepend to empty list:', empty_list.prepend(4))
print('Head:', empty_list.head.value)
print('Tail:', empty_list.tail.value)
print('Length:', empty_list.length)


print(
"""
    EXPECTED OUTPUT:
    ----------------
    Prepend 1 returns: True
    Head: 1
    Node 2's prev: 1
    Tail: 3
    Length: 3
    1 <-> 2 <-> 3
    Prepend to empty list: True
    Head: 4
    Tail: 4
    Length: 1

"""
)
