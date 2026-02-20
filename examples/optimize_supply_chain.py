"""Example: Optimize supply chain."""
from src.optimization.inventory_optimizer import InventoryOptimizer
from src.optimization.route_optimizer import RouteOptimizer

def main():
    inv_opt = InventoryOptimizer()
    reorder, qty = inv_opt.optimize(10000, 7, 10, 50)
    print(f"Reorder Point: {reorder:.0f}")
    print(f"Order Quantity: {qty:.0f}")

if __name__ == "__main__":
    main()
