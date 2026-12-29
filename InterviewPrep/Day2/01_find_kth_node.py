class Node:
    def __init__(self, value):
        self.value = value
        self.next = None


class LinkedList:
    def __init__(self, value):
        new_node = Node(value)
        self.head = new_node
        self.tail = new_node

    def append(self, value):
        new_node = Node(value)
        if self.head == None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node
        return True


def find_kth_from_end(ll: LinkedList, k):   # <== Keep at the left edge. Not inside the class.
    """Return the k-th node from the end of ll.

    If there is no such node, return None.
    """
    # Write your code here
    if k <= 0 or ll.head is None:
        return None

    slow = fast = ll.head

    for _ in range(k):
        if fast is None:
            return None
        fast = fast.next

    while fast:
        slow = slow.next
        fast = fast.next

    return slow
        
    
    
    
    



# 1 -> 2 -> 3 -> 4 -> 5
my_linked_list = LinkedList(1)
my_linked_list.append(2)
my_linked_list.append(3)
my_linked_list.append(4)
my_linked_list.append(5)

print( find_kth_from_end(my_linked_list, 2).value )   # 2nd from the end
print( find_kth_from_end(my_linked_list, 5).value )   # k equals the length
print( find_kth_from_end(my_linked_list, 6) )         # k is too big

print(
"""
    EXPECTED OUTPUT:
    ----------------
    4
    1
    None

"""
)
