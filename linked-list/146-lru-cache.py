class Node:
    # hashmap to store node: value
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.prev = None
        self.next = None


class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        # use doubly link list to track
        # first create a dummy head and tail to easy to delete
        self.cache = {}
        self.head = Node(0, 0)
        self.tail = Node(0, 0)
        self.head.next = self.tail
        self.tail.prev = self.head

    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1
        node = self.cache[key]
        # remove node
        node.prev.next = node.next
        node.next.prev = node.prev

        # move to MRU
        prev = self.tail.prev
        prev.next = node
        node.prev = prev
        node.next = self.tail
        self.tail.prev = node
        return node.value

    def put(self, key: int, value: int) -> None:
        # delete lru
        # put mru
        # if key exist, update value and change to mru
        # get key first, and update value if key exist
        if key in self.cache:
            # take value
            node = self.cache[key]
            # update value
            node.value = value
            # remove node
            node.prev.next = node.next
            node.next.prev = node.prev
            # add node
            prev = self.tail.prev
            prev.next = node
            node.prev = prev
            node.next = self.tail
            self.tail.prev = node
            return
        # key not exist, cache not fill: add new key
        # key not exist, cache fill: delete and add
        if len(self.cache) == self.capacity:
            lru = self.head.next
            self.head.next = lru.next
            lru.next.prev = self.head
            del self.cache[lru.key]
        node = Node(key, value)
        self.cache[key] = node
        # insert
        prev = self.tail.prev
        prev.next = node
        node.prev = prev
        node.next = self.tail
        self.tail.prev = node


# Your LRUCache object will be instantiated and called as such:
# obj = LRUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)
# sc: o(n)
# tc: o(1)
