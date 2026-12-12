class ListNode:
    def __init__(self, value, next_node = None):
        self.value = value
        self.next = next_node


class LinkedList:
    def __init__(self):
        self.head = ListNode(-1) # dummy node
        self.tail = self.head

    
    def get(self, index: int) -> int:
        current = self.head.next

        i = 0
        while current:
            if i == index:
                return current.value
            i += 1
            current = current.next
        
        return -1 # index out of bounds

    
    def insertHead(self, val: int) -> None:
        new_node = ListNode(val)
        new_node.next = self.head.next
        self.head.next = new_node

        # if the list is empty before inserting
        if not new_node.next:
            self.tail = new_node
        

    def insertTail(self, val: int) -> None:
        self.tail.next = ListNode(val)
        self.tail = self.tail.next
        

    def remove(self, index: int) -> bool:
        i = 0
        current = self.head
        # setting curernt to the node before the one we are removing
        while i < index and current:
            i += 1
            current = current.next
        
        # if the node that we are removing and the node before exist, we are safe to remove
        if current and current.next:
            # if the node we are removing is the tail, set the node before to be the tail
            if current.next == self.tail:
                self.tail = current
            
            current.next = current.next.next

            return True

        return False
        

    def getValues(self) -> List[int]:
        current = self.head.next
        result = []
        while current:
            result.append(current.value)
            current = current.next
        
        return result

        
