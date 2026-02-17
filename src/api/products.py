from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from src.config import SessionLocal
from src.models.product import Product, ProductCreate, ProductResponse
from src.services.cache_service import (
    get_product_from_cache,
    set_product_in_cache,
    invalidate_product_cache
)

router = APIRouter(
    prefix="/products",
    tags=["Products"]
)


# ---------------------------
# Database Dependency
# ---------------------------
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# ---------------------------
# CREATE PRODUCT
# ---------------------------
@router.post("/", response_model=ProductResponse)
def create_product(product: ProductCreate, db: Session = Depends(get_db)):

    db_product = Product(
        name=product.name,
        description=product.description,
        price=product.price,
        stock_quantity=product.stock_quantity
    )

    db.add(db_product)
    db.commit()
    db.refresh(db_product)

    return db_product


# ---------------------------
# GET PRODUCT (Cache-Aside)
# ---------------------------
@router.get("/{product_id}", response_model=ProductResponse)
def get_product(product_id: str, db: Session = Depends(get_db)):

    # 1️⃣ Check Redis cache first
    cached_product = get_product_from_cache(product_id)

    if cached_product:
        print("Cache HIT 🚀")
        return cached_product

    print("Cache MISS ❌")

    # 2️⃣ Fetch from database
    product = db.query(Product).filter(Product.id == product_id).first()

    if not product:
        raise HTTPException(status_code=404, detail="Product not found")

    product_dict = {
        "id": product.id,
        "name": product.name,
        "description": product.description,
        "price": product.price,
        "stock_quantity": product.stock_quantity
    }

    # 3️⃣ Store in Redis cache
    set_product_in_cache(product_dict)

    return product_dict


# ---------------------------
# UPDATE PRODUCT
# ---------------------------
@router.put("/{product_id}", response_model=ProductResponse)
def update_product(product_id: str, updated_data: ProductCreate, db: Session = Depends(get_db)):

    product = db.query(Product).filter(Product.id == product_id).first()

    if not product:
        raise HTTPException(status_code=404, detail="Product not found")

    product.name = updated_data.name
    product.description = updated_data.description
    product.price = updated_data.price
    product.stock_quantity = updated_data.stock_quantity

    db.commit()
    db.refresh(product)

    # Invalidate cache after update
    invalidate_product_cache(product_id)

    return product


# ---------------------------
# DELETE PRODUCT
# ---------------------------
@router.delete("/{product_id}")
def delete_product(product_id: str, db: Session = Depends(get_db)):

    product = db.query(Product).filter(Product.id == product_id).first()

    if not product:
        raise HTTPException(status_code=404, detail="Product not found")

    db.delete(product)
    db.commit()

    # Invalidate cache after delete
    invalidate_product_cache(product_id)

    return {"message": "Product deleted successfully"}
