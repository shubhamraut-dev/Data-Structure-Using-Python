class Node:
    def __init__(self, data=None, next=None):
        self.data = data
        self.next = next


class LinkedList:
    def __init__(self):
        self.head = None

    def insert_at_begining(self, data):
        node = Node(data, self.head)
        self.head = node

    def insert_at_end(self, data):
        if not self.head:
            node = Node(data)
            self.head = node
            return

        itr = self.head
        while itr.next:
            itr = itr.next

        node = Node(data)
        itr.next = node

    def print(self):
        if not self.head:
            print("Linked List is empty!")

        itr = self.head
        llstr = ""
        while itr:
            llstr += str(itr.data) + "-->"
            itr = itr.next

        print(llstr)
    
ll = LinkedList()
ll.insert_at_begining(5)
ll.insert_at_begining(83)
ll.insert_at_begining(84)
ll.insert_at_end(10)
ll.insert_at_end(20)



ll.print()