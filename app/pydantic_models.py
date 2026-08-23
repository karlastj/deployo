from datetime import datetime
from decimal import Decimal
from pydantic import BaseModel, ConfigDict

# ==========================================
# 1. TRGOVINE (STORE SCHEMAS)
# ==========================================

class StoreBase(BaseModel):
    """Bazna shema: Sadrži zajednička polja za stvaranje i prikaz trgovine."""
    name: str
    location: str
    is_open: bool = True  # Ako korisnik ne pošalje status, po zadanom je otvoreno (True)


class StoreCreate(StoreBase):
    """Shema za stvaranje (POST): Nasljeđuje sve iz StoreBase bez izmjena.
    Korisnik ne šalje 'id' ni 'created_at' jer to automatski dodjeljuje baza."""
    pass


class StoreUpdate(BaseModel):
    """Shema za ažuriranje (PATCH/PUT): Sva polja su opcionalna ('| None = None').
    Omogućuje klijentu da izmijeni samo jedno polje (npr. samo 'location') bez slanja ostalih."""
    name: str | None = None
    location: str | None = None
    is_open: bool | None = None


class StoreResponse(StoreBase):
    """Shema za odgovor API-ja (GET): Vraća podatke klijentu.
    Dodaje polja 'id' i 'created_at' koja su nastala nakon spremanja u bazu."""
    id: int
    created_at: datetime
    
    # Opcionalno vraća i listu povezanih proizvoda unutar same trgovine
    products: list["ProductResponse"] = []

    # Omogućuje Pydanticu da podatke čita izravno iz SQLAlchemy ORM objekata
    model_config = ConfigDict(from_attributes=True)


# ==========================================
# 2. PROIZVODI (PRODUCT SCHEMAS)
# ==========================================

class ProductBase(BaseModel):
    """Bazna shema: Sadrži osnovne informacije o proizvodu."""
    name: str
    price: Decimal  # Koristimo Decimal umjesto float radi preciznosti financijskih iznosa
    in_stock: bool = True
    store_id: int  # Obavezna poveznica na ID trgovine kojoj proizvod pripada


class ProductCreate(ProductBase):
    """Shema za stvaranje novog proizvoda (POST)."""
    pass


class ProductUpdate(BaseModel):
    """Shema za djelomično ažuriranje proizvoda (PATCH/PUT)."""
    name: str | None = None
    price: Decimal | None = None
    in_stock: bool | None = None
    store_id: int | None = None


class ProductResponse(ProductBase):
    """Shema za odgovor API-ja kod prikaza proizvoda (GET)."""
    id: int
    created_at: datetime

    # Omogućuje pretvaranje SQLAlchemy modela u JSON odgovor
    model_config = ConfigDict(from_attributes=True)
