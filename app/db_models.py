from datetime import datetime
from decimal import Decimal
from sqlalchemy import String, Numeric, ForeignKey, func
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database import Base

class Store(Base):
    __tablename__ = "stores"

    id: Mapped[int] = mapped_column(primary_key=True)
    created_at: Mapped[datetime] = mapped_column(server_default=func.now())
    name: Mapped[str] = mapped_column(String(255))
    location: Mapped[str] = mapped_column(String(255))
    is_open: Mapped[bool] = mapped_column(server_default="true")

    # Relacija 1:N (Jedna trgovina ima više proizvoda)
    # cascade="all, delete-orphan" brisanjem trgovine automatski briše i sve njene proizvode
    products: Mapped[list["Product"]] = relationship(back_populates="store", cascade="all, delete-orphan")


class Product(Base):
    __tablename__ = "products"

    id: Mapped[int] = mapped_column(primary_key=True)
    created_at: Mapped[datetime] = mapped_column(server_default=func.now())
    name: Mapped[str] = mapped_column(String(255))
    price: Mapped[Decimal] = mapped_column(Numeric(10, 2))
    in_stock: Mapped[bool]

    # Vanjski ključ (Foreign Key) koji povezuje proizvod s ID-em trgovine iz tablice 'stores'
    store_id: Mapped[int] = mapped_column(ForeignKey("stores.id"))

    # Relacija N:1 (Omogućuje pristup objektu trgovine iz proizvoda preko 'product.store')
    store: Mapped["Store"] = relationship(back_populates="products")
   