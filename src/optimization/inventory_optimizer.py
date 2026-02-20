"""Inventory optimization."""
from typing import Tuple
import math

class InventoryOptimizer:
    """Multi-echelon inventory optimization."""
    
    def optimize(self, demand_forecast: float, lead_time_days: float,
                holding_cost: float, order_cost: float) -> Tuple[float, float]:
        """Optimize reorder point and quantity.
        
        Args:
            demand_forecast: Annual demand
            lead_time_days: Lead time in days
            holding_cost: Annual holding cost per unit
            order_cost: Cost per order
        
        Returns:
            (reorder_point, order_quantity)
        """
        # Economic Order Quantity (EOQ)
        eoq = math.sqrt(2 * demand_forecast * order_cost / holding_cost)
        
        # Reorder point
        daily_demand = demand_forecast / 365
        reorder_point = daily_demand * lead_time_days
        
        return reorder_point, eoq
