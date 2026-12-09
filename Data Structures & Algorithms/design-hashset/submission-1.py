class MyHashSet:

    def __init__(self):
        self.dicts = {}

    def add(self, key: int) -> None:
        self.dicts[key] = 0

    def remove(self, key: int) -> None:
        self.dicts.pop(key, None)

    def contains(self, key: int) -> bool:
        return True if self.dicts.get(key, -1) == 0 else False


# Your MyHashSet object will be instantiated and called as such:
# obj = MyHashSet()
# obj.add(key)
# obj.remove(key)
# param_3 = obj.contains(key)