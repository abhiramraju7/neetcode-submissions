class Node():
    def __init__(self, key=0, val= 0):
        self.key = key
        self.val = val
        self.next = None
        self.prev= None


class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {}

        self.left = Node()
        self.right = Node()

        self.left.next = self.right
        self.right.prev = self.left


    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1

        node = self.cache[key]

        node.prev.next = node.next
        node.next.prev = node.prev
        
        prev = self.right.prev
        node.prev= prev
        prev.next = node
        self.right.prev = node
        node.next = self.right

        return self.cache[key].val

        

    def put(self, key: int, value: int) -> None:
        if key not in self.cache:
            if len(self.cache) == self.capacity:
                self.cache.pop(self.left.next.key, None)
                self.left.next = self.left.next.next
                self.left.next.prev = self.left
        else:
            old = self.cache[key]
            old.prev.next = old.next
            old.next.prev = old.prev
        node = Node(key,value)
        prev = self.right.prev
        prev.next = node
        node.prev = prev
        node.next = self.right
        self.right.prev = node
            
        self.cache[key] = node
                

                
        
