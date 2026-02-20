"""Supplier selection."""
from typing import Dict, List

class SupplierSelector:
    """Multi-criteria supplier selection."""
    
    CRITERIA_WEIGHTS = {
        'cost': 0.4,
        'lead_time': 0.25,
        'quality': 0.25,
        'reliability': 0.1
    }
    
    def score_supplier(self, supplier: Dict) -> float:
        """Score supplier using weighted criteria.
        
        Args:
            supplier: Supplier attributes
        
        Returns:
            Composite score (0-1)
        """
        score = 0
        for criterion, weight in self.CRITERIA_WEIGHTS.items():
            score += weight * supplier.get(criterion, 0)
        return score
