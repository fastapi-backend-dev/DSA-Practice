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

    def pop_first(self):
        """Remove the first node and return it.

        If the list is empty, return None.
        """
        # Write your code here
        if self.length == 0:
            return None
        temp = self.head
        if self.length == 1:
            self.head = self.tail = None
        else:
            self.head = self.head.next
            temp.next = None
            self.head.prev = None
        self.length -= 1
        return temp
        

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

    def prepend(self, value):
        new_node = Node(value)
        if self.length == 0:
            self.head = new_node
            self.tail = new_node
        else:
            new_node.next = self.head
            self.head.prev = new_node
            self.head = new_node
        self.length += 1
        return True

my_doubly_linked_list = DoublyLinkedList(1)
my_doubly_linked_list.append(2)
my_doubly_linked_list.append(3)

popped = my_doubly_linked_list.pop_first()
print('Popped:', popped.value)
print('Popped next:', popped.next)
print('Head:', my_doubly_linked_list.head.value)
print('Head prev:', my_doubly_linked_list.head.prev)
print('Length:', my_doubly_linked_list.length)

my_doubly_linked_list.pop_first()
print('Popped:', my_doubly_linked_list.pop_first().value)
print('Head:', my_doubly_linked_list.head)
print('Tail:', my_doubly_linked_list.tail)
print('Pop first on empty list:', my_doubly_linked_list.pop_first())


print(
"""
    EXPECTED OUTPUT:
    ----------------
    Popped: 1
    Popped next: None
    Head: 2
    Head prev: None
    Length: 2
    Popped: 3
    Head: None
    Tail: None
    Pop first on empty list: None

"""
)
