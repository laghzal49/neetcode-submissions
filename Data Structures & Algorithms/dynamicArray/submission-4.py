class DynamicArray:
    
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.size = 0
        self.lists = [None] * capacity

    def get(self, i: int) -> int:
        if 0 <= i < self.size:
            return self.lists[i]
        raise IndexError("Index out of bounds")

    def set(self, i: int, n: int) -> None:
        if 0 <= i < self.size:
            self.lists[i] = n
        else:
            raise IndexError("Index out of bounds")
    
    def pushback(self, n: int) -> None:
        if self.size == self.capacity:
            self.resize()
        self.lists[self.size] = n
        self.size += 1

    def popback(self) -> int:
        if self.size == 0:
            raise IndexError("Cannot pop from an empty array")
        val = self.lists[self.size - 1]
        self.lists[self.size - 1] = None
        self.size -= 1
        return val

    def resize(self) -> None:
        self.capacity *= 2
        new_list = [None] * self.capacity
        for i in range(self.size):
            new_list[i] = self.lists[i]
        self.lists = new_list

    def getSize(self) -> int:
        return  self.size
    
    def getCapacity(self) -> int:
        return self.capacity