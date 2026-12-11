from stack import Stack 
from cart import ShoppingCart
from order_queue import OrderQueue
from order import Order
from customer import Customer
from product import Product
from hash_mapping import HashMapping
from bst import BSTNode
from priority_queue import HeapPriorityQueue


from algorithms import (recursive_total_price, fewest_coins, bubble_sort, selection_sort, insertion_sort, binary_search, merge_sort, quick_sort, quick_select)
class Store:
    
    def __init__(self):
        self.products = []
        self.customers = []
        self.orders = []
        self.order_queue = OrderQueue()
        self.processed_order = Stack()
        self.order_counter = 0
        self.product_lookup = HashMapping()
        self.price_bst = None
        self.priority_queue = HeapPriorityQueue()
        self._rush_order_ids = set()


    def find_product(self, product_id: str) -> 'Product | None':
        if product_id not in self.product_lookup:
            return None
        return self.product_lookup.get(product_id)

    def add_customer(self, customer: 'Customer') -> bool:
        if self.find_customer(customer.id) is None:
            self.customers.append(customer)
            return True
        return False

    def find_customer(self, customer_id: str) -> 'Customer':
        for c in self.customers:
            if c.id == customer_id:
                return c
        return None

    def find_order(self, order_id:str):
        for order in self.orders:
            if order.get_id() == order_id:
                return order
        return None

    def get_orders(self):
        return self.orders
    
    def checkout(self,customer_id:str):
        '''Turn the customer's cart into a queued Order and clear the cart.'''
        customer= self.find_customer(customer_id)
        if customer is None:
            return None
        cart= customer.get_cart()
        if cart.is_empty():
            return None 
        self.order_counter +=1
        order = Order(f'O{self.order_counter}', customer, list(cart.get_items()))
        self.orders.append(order)
        self.order_queue.enqueue(order)
        cart.clear()
        return order


    def process_next_order(self):
        """Dequeue the oldest waiting order, mark it PROCESSING, and record it."""

        order = self.order_queue.dequeue() 
        if order is None:
            return None
        order.set_status("PROCESSING")
        self.processed_order.push(order)
        return order
        


    def get_order_history(self):
        """Return processed orders, newest first, leaving the stack unchanged."""

        history=[]
        while not self.processed_order.is_empty():
            history.append(self.processed_order.pop())
        for order in reversed(history):
            self.processed_order.push(order)
        return history 

#MILESTONE 3 UPDATES
    def bubble_sort_products(self):
        bubble_sort(self.products)

    def selection_sort_products(self):
        selection_sort(self.products)

    def insertion_sort_products(self):
        insertion_sort(self.products)

    def binary_search_products(self, product_id: str):
        index = binary_search(self.products, product_id)
        if index == -1:
            return None
        else:
            return self.products[index]

    def recursive_catalog_total(self):
        return recursive_total_price(self.products)

    def calculate_change(self, coins: list[int], amount: int):
        return fewest_coins(coins, amount)

#MILESTONE 4 UPDATES
    def merge_sort_products(self):
        merge_sort(self.products)
    def quick_sort_products(self):
        quick_sort(self.products)
    def quick_select_product(self,k:int) -> 'Product | None' :
        return quick_select(self.products, k)

    #milestone 5 updates
    def add_priority_order(self, order_id, priority):
        '''Place an existing order in the priority queue as a rush order. Smaller numbers processed first'''
        if type(priority) != int or priority not in (1, 2, 3):
            return False
        order = self.find_order(order_id)
        if order is None or order_id in self._rush_order_ids:
            return False

        for i in range(self.order_queue.size()):
            current = self.order_queue.dequeue()
            if current is not order:
                self.order_queue.enqueue(current)
        
        self.priority_queue.insert(order, priority)
        self._rush_order_ids.add(order_id)
        return True

    def process_priority_order(self):
        '''Remove and return the highest-priority rush order. Returns None if there are no more rush orders.'''
        if self.priority_queue.is_empty():
            return None
        return self.priority_queue.remove_min()


    def add_product(self, product: 'Product') -> bool:
            if self.find_product(product.id) is None:
                self.products.append(product)
                self.product_lookup.put(product.get_id(), product)
                if self.price_bst is None:
                    self.price_bst = BSTNode(product.get_price(), [product])
                else:
                    self.price_bst = self.price_bst.put(product.get_price(), product)
                return True
            return False
    
    def find_product_at_or_below_price(self, price):
            if self.price_bst is None:
                return None

            node = self.price_bst.floor(price)
            if node is None:
                return None

            for product in self.products:
                if product.get_price() == node.key:
                    return product

            return None

    def find_product_at_or_above_price(self, price):
            if self.price_bst is None:
                return None

            node = self.price_bst.ceil(price)
            if node is None:
                return None

            for product in self.products:
                if product.get_price() == node.key:
                    return product

            return None
