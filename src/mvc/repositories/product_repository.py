import os, sys
import pandas as pd

from pathlib import Path
# Add the project root so this file can also be run directly.
sys.path.insert(0, str(Path(__file__).resolve().parents[3]))

from src.config import get_db_config
from src.mvc.repositories.database import Database
from src.mvc.models.product import Product

COLUMNS = "productID, description, price, stock"

class ProductRepository:
    def __init__(self, database: Database) -> None:
        self.db = database

    #4 
    def show(self, id: int | str = 0) -> Product | None:
        sql = f"""SELECT {COLUMNS} FROM products WHERE productID = %s """
        rows = self.db.execute_select(sql, (id,))
        return self._to_product(rows[0]) if rows else None

    #5
    def list_all(self) -> list[Product]:   # funciona con la validacion
        #sql = f"SELECT {COLUMNS} FROM products"
        sql = f"SELECT {COLUMNS} FROM products where lower(description) like %s"
        #rows = self.db.execute_select(sql)
        rows = self.db.execute_select(sql, ("%queso%",))
        return [self._to_product(row) for row in rows]        

    def _to_product(self, row: dict) -> Product:
        return Product(        # No importa el orden de los atributos
            productID=row["productID"],
            description=row["description"],
            price=row["price"],
            stock=row["stock"],
        )



def main() -> None:
    db = None
    try:
        db = Database(get_db_config())
        repository = ProductRepository(db)

        product = repository.show(11)            
        print(product)

        print()
        lista = repository.list_all()
        print("Listado de Productos")
        print(" ID Descripcion               price  stock")
        for art in lista:
            print(f"{art.productID:>3} {art.description[:20]:<20} {art.price:>10,.2f} {art.stock:>5} ")
        print()

    finally:
        if db is not None:
            db.close()


if __name__ == "__main__":
    os.system("cls")
    main()
    print("\n. . . H e c h o")

