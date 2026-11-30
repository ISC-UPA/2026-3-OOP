import os
from dataclasses import dataclass, field
from datetime import date
from decimal import Decimal

@dataclass
class OrderDetail:
    """Una línea del ticket: un producto, su precio de venta y la cantidad."""
    productID: int
    price: Decimal
    quantity: int
    description: str = ""  # solo para mostrar en el ticket

    def __post_init__(self) -> None:
        if self.quantity <= 0:
            raise ValueError("La cantidad debe ser mayor a cero")
        if self.price < 0:
            raise ValueError("El precio no puede ser negativo")

    @property
    def subtotal(self) -> Decimal:
        return self.price * self.quantity


@dataclass
class Order:
    """Una orden (ticket): quién vendió, cuándo y qué productos."""
    orderID: int | None
    order_date: date
    employeeID: int
    #order_id: int | None = None  # None = todavía no se guarda en la base de datos

    employee_name: str  = ""      # solo para mostrar en el ticket
    details: list[OrderDetail] = field(default_factory=list)   # = []

    @property
    def total(self) -> Decimal:
        return sum((detalle.subtotal for detalle in self.details), Decimal(0))
    

def main():
    detalles = [
        OrderDetail(1, 20, 1, "Coca"),
        OrderDetail(2, 18, 2, "Pepsi")
    ]
    orden = Order(1, date.fromisoformat("2000-01-02"),  10, "pepito", detalles)
    print(orden)
    print("Total de la Orden:", orden.total)


if __name__ == "__main__":
    os.system("cls" if os.name == "nt" else "clear")
    main()
    print("\n. . . H e c h o")


    
    
    