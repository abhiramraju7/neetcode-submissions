class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {}
        self.q = deque()
        

    def get(self, key: int) -> int:
        if key in self.cache:
            if key in self.q:
                self.q.remove(key)
            self.q.append(key)
            return self.cache[key]
        return -1
        

    def put(self, key: int, value: int) -> None:
        if key not in self.cache:
            if len(self.cache) == self.capacity:
                lr_key = self.q.popleft()
                self.cache.pop(lr_key, None)
        if key in self.q:
            self.q.remove(key)
        self.q.append(key)
        self.cache[key] = value
                
        
