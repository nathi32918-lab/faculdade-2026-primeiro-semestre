class Node:
    def __init__(self, value: int = 0, next_node: Node = None):
        self.value: int = value
        self.next_node: Node = next_node

class LinkedList:
    def __init__(self):
        self.head = None 
        self.tail = None 

    def print_list(self):
        current = self.head
        while current:
            print(f'value: {current.value} -> next: {current.next_node}')
            current = current.next_node                        

    def add_tail(self, value: int):
        # print(f'value: {value}')
        new_node = Node(value)                    
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:             
            new_node.next_node = None
            self.tail.next_node = new_node            
            current_tail = self.tail            
            self.tail = new_node            
            current_tail.next_node = self.tail
                
    def reverse(self):
        current = self.head
        references = []

        while current:
            references.append(current)
            current = current.next_node            
        
        # self.head.next_node = None        

        for index in range(len(references) - 1, 1, -1):
            node = references[index]
            # node.next_node = None
            # print(f'node: {node.value}')
            next_node = references[index - 1]
            # print(f'next_node: {next_node.value}')
            node.next_node = next_node
        
        references[0].next_node = None

        self.head = references[len(references) - 1]
        self.tail = references[0]

        # print(f'head: {self.head.value}')
        # print(f'head next_node: {self.head.next_node.value}')
        # print(f'tail: {self.tail.value}')
        # print(f'tail next_node: {self.tail.next_node}')

        




ll = LinkedList()
for n in range(11):
    ll.add_tail(n)
ll.print_list()
ll.reverse()
# ll.print_list()
