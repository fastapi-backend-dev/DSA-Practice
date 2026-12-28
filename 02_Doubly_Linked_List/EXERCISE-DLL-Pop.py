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

    def pop(self):
        """Remove the last node and return it.

        If the list is empty, return None.
        """
        # Write your code here
        if self.length == 0:
            return None
        temp = self.tail
        self.tail = self.tail.prev if self.length > 1 else self.head

        self.tail.next = None
        temp.prev = None

        self.length -= 1
        if self.length == 0:
            self.head = self.tail = None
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

my_doubly_linked_list = DoublyLinkedList(1)
my_doubly_linked_list.append(2)
my_doubly_linked_list.append(3)

popped = my_doubly_linked_list.pop()
print('Popped:', popped.value)
print('Popped prev:', popped.prev)
print('Tail:', my_doubly_linked_list.tail.value)
print('Tail next:', my_doubly_linked_list.tail.next)
print('Length:', my_doubly_linked_list.length)

my_doubly_linked_list.pop()
print('Popped:', my_doubly_linked_list.pop().value)
print('Head:', my_doubly_linked_list.head)
print('Tail:', my_doubly_linked_list.tail)
print('Pop on empty list:', my_doubly_linked_list.pop())



"""
    EXPECTED OUTPUT:
    ----------------
    Popped: 3
    Popped prev: None
    Tail: 2
    Tail next: None
    Length: 2
    Popped: 1
    Head: None
    Tail: None
    Pop on empty list: None

"""
