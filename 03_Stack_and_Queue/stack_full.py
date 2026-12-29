class Node:
    def __init__(self, value):
        self.value = value
        self.next = None


class Stack:
    def __init__(self, value):
        new_node = Node(value)
        self.top = new_node
        self.height = 1

    def push(self, value):
        new_node = Node(value)
        if self.height == 0:
            self.top = new_node
        else:
            new_node.next = self.top
            self.top = new_node
        self.height += 1
        return True

    def pop(self):
        if self.height == 0:
            return  None
        temp = self.top
        self.top = self.top.next
        temp.next = None
        self.height -= 1
        return temp

    def print_stack(self):
        temp = self.top
        while temp:
            print(temp.value)
            temp = temp.next


my_stack = Stack(4)
my_stack.push(3)
my_stack.push(2)
my_stack.push(1)

print('Before pop():')
my_stack.print_stack()

popped = my_stack.pop()

print('\nPopped node:', popped.value)
print('Popped node next:', popped.next)

print('\nAfter pop():')
my_stack.print_stack()
print('Height:', my_stack.height)

empty_stack = Stack(7)
empty_stack.pop()

print('\nPop from an empty stack:', empty_stack.pop())
print('Height:', empty_stack.height)

print(
"""
    EXPECTED OUTPUT:
    ----------------
    Before pop():
    1
    2
    3
    4

    Popped node: 1
    Popped node next: None

    After pop():
    2
    3
    4
    Height: 3

    Pop from an empty stack: None
    Height: 0

"""
)
