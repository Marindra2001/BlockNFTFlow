# test_blocknftflow.py
"""
Tests for BlockNFTFlow module.
"""

import unittest
from blocknftflow import BlockNFTFlow

class TestBlockNFTFlow(unittest.TestCase):
    """Test cases for BlockNFTFlow class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = BlockNFTFlow()
        self.assertIsInstance(instance, BlockNFTFlow)
        
    def test_run_method(self):
        """Test the run method."""
        instance = BlockNFTFlow()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
