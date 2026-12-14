class Node:
    def __init__(self,k,v):
        self.key=k
        self.value=v
        self.prev=None
        self.next=None
    
class LRUCache:
    def __init__(self,capa:int):
        self.capacity=capa
        self.cache={}
        self.left=Node(0,0)
        self.right=Node(0,0)
        self.left.next=self.right
        self.right.prev=self.left

    def remove(self,node):
        prev=node.prev
        next=node.next
        prev.next=next
        next.prev=prev
    
    def insert(self,node):
        prev=self.right.prev
        prev.next=node
        node.prev=prev
        node.next=self.right
        self.right.prev=node
    
    def get(self,k:int)->int:
        if k in self.cache:
            node=self.cache[k]
            self.remove(self.cache[k])
            self.insert(self.cache[k])
            return node.value
        else:
            return -1

    def put(self,k:int,v:int)->None:
        if k in self.cache:
            self.remove(self.cache[k])
        node=Node(k,v)
        self.cache[k]=node
        self.insert(self.cache[k])
        if (len(self.cache)>self.capacity):
            lru=self.left.next
            self.remove(lru)
            del self.cache[lru.key]





