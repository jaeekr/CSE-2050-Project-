#Milestone 5 
import unittest 
from node import Node
from linked_list import LinkedList
from stack import Stack
from order_queue import OrderQueue
from order import Order
from product import Product
from customer import Customer
from cart import ShoppingCart
from store import Store
from algorithms import (recursive_total_price, fewest_coins, bubble_sort, selection_sort, insertion_sort, binary_search, merge_sort, quick_sort, quick_select)
from entry import Entry
from hash_mapping import HashMapping
from bst import BSTNode
from priority_queue import HeapPriorityQueue

class TestBSTNode(unittest.TestCase):
    def test_get(self):
        root = BSTNode(50.0, ["A"])
        root = root.put(25.0, ["B"])
        root = root.put(80.0, ["C"])

        self.assertIs(root.get(50.0), root)
        self.assertEqual(root.get(25.0).value, ["B"])
        self.assertEqual(root.get(80.0).value, ["C"])
        self.assertRaises(KeyError, root.get, 60.0)
        self.assertRaises(KeyError, root.get, 1.0)

    def test_floor_and_ceil(self):
        root = BSTNode(50.0, ["A"])
        root = root.put(25.0, ["B"])
        root = root.put(80.0, ["C"])
        root = root.put(40.0, ["D"])

        self.assertEqual(root.floor(60.0).key, 50.0)
        self.assertEqual(root.floor(45.0).key, 40.0)
        self.assertEqual(root.floor(25.0).key, 25.0)
        self.assertEqual(root.ceil(60.0).key, 80.0)
        self.assertEqual(root.ceil(30.0).key, 40.0)
        self.assertEqual(root.ceil(80.0).key, 80.0)

    def test_remove_cases(self):
        root = BSTNode(50.0, ["A"])
        for price in (25.0, 80.0, 10.0, 30.0, 60.0, 90.0):
            root = root.put(price, ["x"])
        self.assertEqual(root.weight, 7)

        root = root.remove(10.0)
        self.assertRaises(KeyError, root.get, 10.0)
        self.assertEqual(root.weight, 6)

        root = root.remove(25.0)
        self.assertRaises(KeyError, root.get, 25.0)
        self.assertEqual(root.left.key, 30.0)
        self.assertEqual(root.weight, 5)

        root = root.remove(80.0)
        self.assertRaises(KeyError, root.get, 80.0)
        self.assertEqual(root.right.key, 90.0)
        self.assertEqual(root.right.left.key, 60.0)
        self.assertEqual(root.weight, 4)

        root = root.remove(999.0)
        self.assertEqual(root.weight, 4)

        self.assertIsNone(BSTNode(10.0, ["A"]).remove(10.0))

    def test_duplicate_price_values(self):
        root = BSTNode(50.0, ["A"])
        root = root.put(25.0, ["B"])
        root = root.put(80.0, ["C"])

        same_root = root.put(50.0, ["D"])
        self.assertIs(same_root, root)
        root = root.put(25.0, ["E"])

        self.assertEqual(root.get(50.0).value, ["A", "D"])
        self.assertEqual(root.get(25.0).value, ["B", "E"])
        self.assertEqual(root.weight, 3)    

    def test_boundary_cases(self):
        root = BSTNode(50.0, ["A"])
        root = root.put(25.0, ["B"])
        root = root.put(80.0, ["C"])

        self.assertIsNone(root.floor(24.99))     
        self.assertEqual(root.floor(500.0).key, 80.0)
        self.assertIsNone(root.ceil(80.01))     
        self.assertEqual(root.ceil(1.0).key, 25.0)

        single = BSTNode(10.0, ["A"])
        self.assertEqual(single.floor(10.0).key, 10.0)
        self.assertEqual(single.ceil(10.0).key, 10.0)
        self.assertIsNone(single.floor(5.0))
        self.assertIsNone(single.ceil(15.0))
        self.assertRaises(KeyError, single.get, 5.0)

    def test_put_triggers_left_rotation(self):
        root = BSTNode(10.0, ["A"])
        root = root.put(20.0, ["B"])
        root = root.put(30.0, ["C"])
        self.assertEqual(root.key, 10.0)        
        root = root.put(40.0, ["D"])

        self.assertEqual(root.key, 20.0)
        self.assertEqual(root.left.key, 10.0)
        self.assertEqual(root.right.key, 30.0)
        self.assertEqual(root.right.right.key, 40.0)

    def test_put_triggers_right_rotation(self):
        root = BSTNode(40.0, ["A"])
        root = root.put(30.0, ["B"])
        root = root.put(20.0, ["C"])
        self.assertEqual(root.key, 40.0)         
        root = root.put(10.0, ["D"])

        self.assertEqual(root.key, 30.0)
        self.assertEqual(root.left.key, 20.0)
        self.assertEqual(root.right.key, 40.0)
        self.assertEqual(root.left.left.key, 10.0)

class TestPriority:
    def test_empty_queue():
        pq = HeapPriorityQueue()
        assert len(pq) == 0
        assert pq.is_empty() is True
        assert pq.find_min() == None
        assert pq.remove_min() == None

    def test_insert_find_min_and_remove_min_priority_order():
        pq = HeapPriorityQueue()
        pq.insert("low", 3)
        pq.insert("high", 1)
        pq.insert("medium", 2)

        assert pq.insert("incorrect", 5) == ValueError
        assert pq.insert("incorrect", 0) == ValueError
        assert pq.insert("incorrect", -2) == ValueError

        assert len(pq) == 3
        assert pq.is_empty() is False

        assert pq.find_min() == "high"
        assert len(pq) == 3
        assert pq.remove_min() == "high"
        assert len(pq) == 2
        assert pq.remove_min() == "medium"
        assert len(pq) == 1
        assert pq.remove_min() == "low"
        assert len(pq) == 0
        assert pq.is_empty() is True
    
    def test_fifo_order_for_equal_priorities():
        pq = HeapPriorityQueue()
        pq.insert("p2_first", 2)
        pq.insert("p1_first", 1)
        pq.insert("p2_second", 2)
        pq.insert("p1_second", 1)
        pq.insert("p1_third", 1)
        

        assert pq.remove_min() == "p1_first"
        assert pq.find_min() == "p1_second"
        assert pq.remove_min() == "p1_second"
        assert pq.find_min() == "p1_third"
        assert pq.remove_min() == "p1_third"
        assert pq.remove_min() == "p2_first"
        assert pq.remove_min() == "p2_second"

if __name__ == "__main__":
    unittest.main()

if __name__ == "__main__":
    unittest.main()
