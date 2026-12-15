"""Structured data models using @dataclass and fixed constant sets with Enum."""

from dataclasses import dataclass, field
from enum import Enum


class OrderStatus(Enum):
    PENDING = "pending"
    SHIPPED = "shipped"
    DELIVERED = "delivered"


@dataclass
class Product:
    name: str
    price: float
    quantity: int = 1
    tags: list[str] = field(default_factory=list)

    def total_cost(self) -> float:
        return self.price * self.quantity


if __name__ == "__main__":
    item_1 = Product("Laptop", 55000.0, quantity=2, tags=["electronics", "work"])
    item_2 = Product("Laptop", 55000.0, quantity=2, tags=["electronics", "work"])
    status = OrderStatus.SHIPPED

    print(item_1)
    print(f"Total cost: Rs {item_1.total_cost():,}")
    print(f"Are items equal? {item_1 == item_2}")
    print(f"Order status: {status.name} -> {status.value}")