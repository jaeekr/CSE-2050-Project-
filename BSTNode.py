class BSTNode:
    def __init__(self, key, value):
        pass
    def get(self, key):
        pass
    def put(self, key, value):
        pass
    def floor(self, key):
        pass
    def ceil(self, key):
        pass
    def remove(self, key):
        pass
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
        
        return new
