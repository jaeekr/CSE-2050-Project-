class PriorityEntry:
    '''An item and its priority is stored in the priority queue, equal priority entries come out in the inserted order.'''
    def __init__(self, item, priority):
        self.item = item
        self.priority = priority
        self.counter = None

    def __lt__(self, other):
        '''Return True if this entry should be removed before the other. Counter determines which has been added first so they come out in inserted order if the priorities are equal'''
        if type(other) is not PriorityEntry:
            return TypeError
        if self.priority == other.priority:
            return self.counter < other.counter
        return self.priority < other.priority

class HeapPriorityQueue:
    '''a min heap priority queue of PriorityEntry objects'''
    def __init__(self):
        '''Create an empty priority queue and initialize the insertion counter.'''
        self._entries = []
        self._counter = 0

    def insert(self, item, priority):
        '''inserts an item as long as it has a valid priority number (between 1 and 3), then upheaps to restore heap order.'''
        if type(priority) == int and priority <= 3 and priority >= 1:
            entry = PriorityEntry(item, priority)
            self._entries.append(entry)
            entry.counter = self._counter
            self._counter += 1
            self._upheap(len(self._entries) - 1)            
        else:
            raise ValueError("Priority must be 1, 2, or 3.")


    def find_min(self):
        '''return the highest priority item without removing it (remember highest priority is 1, then it goes 2, then it goes 3, so its index 0 for a min heap)'''
        if self.is_empty():
            raise IndexError("Priority queue is empty.")
        return self._entries[0].item  

    def remove_min(self):
        '''removed highest priority item'''
        if self.is_empty():
            raise IndexError("Priority queue is empty.")
        L = self._entries
        item = L[0].item
        last = L.pop()
        if L:
            L[0] = last
            self._downheap(0)
        return item

    def __len__(self):
        """Return the number of entries currently in the queue."""
        return len(self._entries)

    def is_empty(self):
        '''returns true if the queue is empty and false if it isnt'''
        if len(self._entries) == 0:
            return True
        else:
            return False

    def _swap(self, a, b):
        '''swaps the entries at index's a and b'''
        self._entries[a], self._entries[b] = self._entries[b], self._entries[a]

    def _upheap(self, i):
        '''move entry up until its parent is not higher'''
        parent = (i - 1) // 2
        if i > 0 and self._entries[i] < self._entries[parent]:
            self._swap(i, parent)
            self._upheap(parent)

    def _children(self, i):
        '''returns a list of children of the entry at index i'''
        left = 2 * i + 1
        right = 2 * i + 2
        return [idx for idx in (left, right) if idx < len(self._entries)]

    def _downheap(self, i):
        '''move entry down until its not larger than its children'''
        L = self._entries
        children = self._children(i)
        if children:
            child = min(children, key=lambda idx: L[idx])
            if L[child] < L[i]:
                self._swap(i, child)
                self._downheap(child)
