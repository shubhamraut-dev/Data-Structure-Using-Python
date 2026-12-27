class Node:
    def __init__(self, data=None, next=None):
        self.data = data
        self.next = next

class linkedList:
    def __init__(self):
        self.head = None

    def insert_at_begining(self, data):
        node = Node(data, self.head)
        self.head = node

    def insert_at_end(self, data):
        if not self.head:
            self.head = Node(data, None)
            return
         
        itr = self.head
        while itr.next:
            itr = itr.next
        itr.next = Node(data, None)
    
    def insert_values(self, data_list):
        self.head = None
        for data in data_list:
            self.insert_at_end(data)

    def print(self):
        if self.head is None:
            print("Linked list is empty")
            return
        
        linked_list_str = ""
        itr = self.head
        while itr:
            linked_list_str += itr.data + "-->"
            itr = itr.next

        print(linked_list_str)
        return
    def get_length(self):
        lenth = 0
        itr = self.head
        while itr:
            lenth += 1
            itr = itr.next
        return lenth
    
    def remove_at(self, pos):
        if self.head is None:
            print("Linked List is empty")
            return
        if pos == 0: 
            self.head = self.head.next

        if 0 <= pos and self.get_length() > pos:
            pos_tracker = 0
            itr = self.head
            while itr:
                if pos_tracker == pos-1:
                    itr.next = itr.next.next
                    break
                pos_tracker += 1

                itr = itr.next
        else:
            print("Invalid index")

    def insert_after_value(self, data_after, data_to_insert):
        if not self.head:
            print("Linked list is empty!")

        itr = self.head
        while itr:
            if itr.data == data_after:
                node = Node(data_to_insert, itr.next)
                itr.next = node
                break
            itr = itr.next
        else:
            print("no data found!")

    def remove_by_value(self, data):
        if not self.head:
            print("Linked list is empty!")

        itr = self.head
        while itr:
            if itr.data == data:
                itr.next = itr.next.next
                break

            itr = itr.next

ll = linkedList()
# ll.insert_at_begining("84")
# ll.insert_at_begining("9")
# ll.insert_at_begining("0")
# ll.insert_at_end("10")
# ll.insert_at_end("0")

ll.insert_values(['Banana','Mango','Grapes','Orange'])
ll.print()

ll.insert_after_value("Grapes","Apple")

ll.get_length()

ll.remove_by_value('Mango')
# ll.remove_at(2)
ll.print()