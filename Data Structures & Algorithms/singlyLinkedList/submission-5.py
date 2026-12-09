from typing import List

class Node:
    def __init__(self, val: int = None) -> None:
        self.val = val
        self.node_next = None

class LinkedList:
    def __init__(self) -> None:
        self.root = None

    def get(self, index: int) -> int:
        i = 0
        curr = self.root
        while curr:
            if i == index:
                return curr.val
            i += 1
            curr = curr.node_next
        return -1

    def insertHead(self, val: int) -> None:
        new = Node(val)
        new.node_next = self.root
        self.root = new

    def insertTail(self, val: int) -> None:
        new = Node(val)
        if not self.root:
            self.root = new
            return
        curr = self.root
        while curr.node_next:
            curr = curr.node_next
        curr.node_next = new

    def remove(self, index: int) -> bool:
        if not self.root or index < 0:
            return False
        if index == 0:
            self.root = self.root.node_next
            return True
        
        i = 0
        curr = self.root
        prev = None
        while curr:
            if i == index:
                prev.node_next = curr.node_next
                return True
            prev = curr
            curr = curr.node_next
            i += 1
        return False

    def getValues(self) -> List[int]:
        l = []
        curr = self.root
        while curr:
            l.append(curr.val)
            curr = curr.node_next
        return l
