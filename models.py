from dataclasses import dataclass

@dataclass
class Order:
    order_id: int
    product: str
    status: str
