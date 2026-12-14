# test_neuralblockexplorer.py
"""
Tests for NeuralBlockExplorer module.
"""

import unittest
from neuralblockexplorer import NeuralBlockExplorer

class TestNeuralBlockExplorer(unittest.TestCase):
    """Test cases for NeuralBlockExplorer class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = NeuralBlockExplorer()
        self.assertIsInstance(instance, NeuralBlockExplorer)
        
    def test_run_method(self):
        """Test the run method."""
        instance = NeuralBlockExplorer()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
