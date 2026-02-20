# Supply Chain Optimizer

AI-powered optimization for inventory, routing, and supplier selection.

## Features

- **Inventory Optimization**: Multi-echelon safety stock optimization
- **Route Planning**: Vehicle routing with time windows and capacity
- **Supplier Selection**: Multi-criteria decision making with risk scoring
- **Scenario Simulation**: Monte Carlo disruption modeling
- **Integration**: ERP system connectors

## Architecture

```mermaid
graph LR
    A["Demand Forecast"] --> B["Inventory Optimizer"]
    A --> C["Route Planner"]
    A --> D["Supplier Selector"]
    B --> E["Execution Layer"]
    C --> E
    D --> E
    E --> F["ERP Systems"]
```

## Quick Start

```python
from src.optimization.inventory_optimizer import InventoryOptimizer

optimizer = InventoryOptimizer()
reorder_point, order_quantity = optimizer.optimize(
    demand_forecast=1000,
    lead_time_days=7,
    holding_cost=10,
    order_cost=50
)
```

## Dependencies

- ortools >= 9.0
- scipy >= 1.7.0
- numpy >= 1.21.0
- pandas >= 1.3.0
- pydantic >= 1.10.0
- networkx >= 2.6.0

## License

MIT License - see LICENSE file for details
