class BSTNode:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.left = None
        self.right = None
        self.weight = 1

    def get(self, key):
        if self.key == key : return self
        if self.key > key:
            if self.left: return self.left.get(key)
        if self.key < key:
            if self.right: return self.right.get(key)
        raise  KeyError
        
    def put(self, key, value):

        if key == self.key:
            self.value.extend(value if isinstance(value, list) else [value])
            return self                      

        old_weight = self.weight
        if key < self.key:
            if self.left is not None:
                self.left = self.left.put(key, value)
            else:
                self.left = BSTNode(key, list(value) if isinstance(value, list) else [value])
        else:
            if self.right is not None:
                self.right = self.right.put(key, value)
            else:
                self.right = BSTNode(key, list(value) if isinstance(value, list) else [value])

        left_w, right_w = self.update_weight()
        if self.weight == old_weight:       
            return self

        if (max(left_w, right_w) + 1) / (min(left_w, right_w) + 1) >= 4:
            if left_w > right_w:
                return self.rotate_right(None)
            return self.rotate_left(None)
        return self

    def update_weight(self):
        left_w = self.left.weight if self.left else 0
        right_w = self.right.weight if self.right else 0
        self.weight = left_w + right_w + 1
        return left_w, right_w


    def floor(self, key):
        if self.key == key: return self
        if self.key> key:
            if self.left: return self.left.floor(key)
            else: return None
        if self.key < key:
            if self.right:
                temp_node = self.right.floor(key)
                if temp_node: return temp_node
                else: return self
            else: return self

    def ceil(self, key):
        if self.key == key: return self
        if self.key < key:
            if self.right: return self.right.ceil(key)
            else: return None
        if self.key > key:
            if self.left:
                temp_node = self.left.ceil(key)
                if temp_node: return temp_node
                else: return self
            else: return self

    def remove(self, key):
        if key < self.key:
            if self.left:
                self.left = self.left.remove(key)
        elif key > self.key:
            if self.right:
                self.right = self.right.remove(key)
        else:
            if self.left is None: return self.right
            if self.right is None: return self.left

            temp_node = self.right
            while temp_node .left is not None:
                temp_node  = temp_node .left
            self.key = temp_node .key
            self.value = temp_node .value
            self.right = self.right.remove(temp_node .key)
        self.update_weight()
        return self


            

    def rotate_left(self, parent):
        old = self
        new = self.right

        if parent:
            if parent.left is self:
                parent.left = new
            else:
                parent.right = new

        old.right = new.left
        new.left = old

        old.update_weight()
        new.update_weight()

        return new
    def rotate_right(self, parent):

        old = self
        new = self.left

        if parent:
            if parent.left is self:
                parent.left = new
            else:
                parent.right = new

        old.left = new.right
        new.right = old

        old.update_weight()
        new.update_weight()
        
        return new
