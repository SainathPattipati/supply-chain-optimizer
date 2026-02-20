"""Test optimization."""
import pytest
from src.optimization.inventory_optimizer import InventoryOptimizer

def test_inventory_optimization():
    opt = InventoryOptimizer()
    reorder, qty = opt.optimize(10000, 7, 10, 50)
    assert reorder > 0
    assert qty > 0
