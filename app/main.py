from typing import List
from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import engine, get_db
import app.db_models as models
import app.pydantic_models as schemas

# Kreiranje tablica u bazi (ako već ne postoje)
models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Store & Product API")

# ==========================================
# STORES ENDPOINTS
# ==========================================

@app.post("/stores", response_model=schemas.StoreResponse, status_code=status.HTTP_201_CREATED)
def create_store(store: schemas.StoreCreate, db: Session = Depends(get_db)):
    db_store = models.Store(**store.model_dump())
    db.add(db_store)
    db.commit()
    db.refresh(db_store)
    return db_store


@app.get("/stores/{id}", response_model=schemas.StoreResponse)
def read_store(id: int, db: Session = Depends(get_db)):
    db_store = db.query(models.Store).filter(models.Store.id == id).first()
    if not db_store:
        raise HTTPException(status_code=404, detail="Store not found")
    return db_store


@app.patch("/stores/{id}", response_model=schemas.StoreResponse)
def update_store(id: int, store_update: schemas.StoreUpdate, db: Session = Depends(get_db)):
    db_store = db.query(models.Store).filter(models.Store.id == id).first()
    if not db_store:
        raise HTTPException(status_code=404, detail="Store not found")

    # Dohvati samo polja koja su poslana u requestu za parcijalni update
    update_data = store_update.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_store, key, value)

    db.commit()
    db.refresh(db_store)
    return db_store


@app.delete("/stores/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_store(id: int, db: Session = Depends(get_db)):
    db_store = db.query(models.Store).filter(models.Store.id == id).first()
    if not db_store:
        raise HTTPException(status_code=404, detail="Store not found")
    
    db.delete(db_store)
    db.commit()
    return None


@app.get("/stores", response_model=List[schemas.StoreResponse])
def list_stores(db: Session = Depends(get_db)):
    return db.query(models.Store).all()


# ==========================================
# PRODUCTS ENDPOINTS
# ==========================================

@app.post("/products", response_model=schemas.ProductResponse, status_code=status.HTTP_201_CREATED)
def create_product(product: schemas.ProductCreate, db: Session = Depends(get_db)):
    # Provjera postoji li store kojem se pridružuje proizvod
    db_store = db.query(models.Store).filter(models.Store.id == product.store_id).first()
    if not db_store:
        raise HTTPException(status_code=400, detail="Associated store does not exist")

    db_product = models.Product(**product.model_dump())
    db.add(db_product)
    db.commit()
    db.refresh(db_product)
    return db_product


@app.get("/products/{id}", response_model=schemas.ProductResponse)
def read_product(id: int, db: Session = Depends(get_db)):
    db_product = db.query(models.Product).filter(models.Product.id == id).first()
    if not db_product:
        raise HTTPException(status_code=404, detail="Product not found")
    return db_product


@app.patch("/products/{id}", response_model=schemas.ProductResponse)
def update_product(id: int, product_update: schemas.ProductUpdate, db: Session = Depends(get_db)):
    db_product = db.query(models.Product).filter(models.Product.id == id).first()
    if not db_product:
        raise HTTPException(status_code=404, detail="Product not found")

    update_data = product_update.model_dump(exclude_unset=True)

    # Ako se mijenja store_id, provjeri postoji li novi store
    if "store_id" in update_data:
        db_store = db.query(models.Store).filter(models.Store.id == update_data["store_id"]).first()
        if not db_store:
            raise HTTPException(status_code=400, detail="Associated store does not exist")

    for key, value in update_data.items():
        setattr(db_product, key, value)

    db.commit()
    db.refresh(db_product)
    return db_product


@app.delete("/products/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_product(id: int, db: Session = Depends(get_db)):
    db_product = db.query(models.Product).filter(models.Product.id == id).first()
    if not db_product:
        raise HTTPException(status_code=404, detail="Product not found")
    
    db.delete(db_product)
    db.commit()
    return None


@app.get("/products", response_model=List[schemas.ProductResponse])
def list_products(db: Session = Depends(get_db)):
    return db.query(models.Product).all()
