"""
LL: Partition List ( ** LeetCode 86 ** )
⚠️ Advanced challenge
This is a big step up from the earlier linked list exercises. Lots of students find it tough at this point,
so don't worry if it takes a while.
Grab paper and draw the list. Follow each pointer one step at a time.
Go for understanding, not speed. Getting stuck is part of learning this.
It's fine to skip it for now and come back later.

Write partition_list(x).
Rearrange the nodes so every value less than x comes before every value greater than or equal to x. For 3 -> 8 -> 5 -> 10 -> 2 -> 1
and x = 5, the result is 3 -> 2 -> 1 -> 8 -> 5 -> 10.

Keep the original order inside each group. That's why 8 stays in front of 5 above. A value equal to x goes in the second group.
Move the nodes themselves by changing next pointers. Don't change any values, and don't create new nodes for the values.
A dummy node to start a chain is fine. Update self.head and return nothing.

This is LeetCode 86, Partition List. LeetCode returns the new head. This one updates self.head instead.
"""
class Node:
    def __init__(self, value):
        self.value = value
        self.next = None


class LinkedList:
    def __init__(self, value):
        new_node = Node(value)
        self.head = new_node
        self.length = 1

    def partition_list(self, x):
        """Put the values less than x before the values greater than or equal
        to x.
        """
        # Write your code here
        d1 = Node(0)
        d2 = Node(0)
        prev1 = d1
        prev2 = d2
        current = self.head
        while current:
            next_node = current.next
            if current.value < x:
                prev1.next = current
                prev1 = current
            else:
                prev2.next = current
                prev2 = current
            current = next_node
        prev2.next = None
        prev1.next = d2.next
        self.head = d1.next
        

    def append(self, value):
        new_node = Node(value)
        if self.length == 0:
            self.head = new_node
        else:
            current = self.head
            while current.next is not None:
                current = current.next
            current.next = new_node
        self.length += 1

    def print_list(self):
        values = []
        temp = self.head

        while temp is not None:
            values.append(str(temp.value))
            temp = temp.next

        print(" -> ".join(values) if values else "empty list")

# 3 -> 8 -> 5 -> 10 -> 2 -> 1,  x = 5
my_linked_list = LinkedList(3)
for value in [8, 5, 10, 2, 1]:
    my_linked_list.append(value)

my_linked_list.partition_list(5)
my_linked_list.print_list()


# 1 -> 4 -> 3 -> 2 -> 5 -> 2,  x = 3   (3 equals x)
my_linked_list = LinkedList(1)
for value in [4, 3, 2, 5, 2]:
    my_linked_list.append(value)

my_linked_list.partition_list(3)
my_linked_list.print_list()

print(
"""
    EXPECTED OUTPUT:
    ----------------
    3 -> 2 -> 1 -> 8 -> 5 -> 10
    1 -> 2 -> 2 -> 4 -> 3 -> 5

"""
)
