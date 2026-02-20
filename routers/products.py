from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from fastapi import Query
from core.database import get_db
from core.security import get_current_user, get_current_admin_user
from models.user import User

from schemas.product import Product, ProductResponse
from crud import product as crud_product

router = APIRouter(prefix="/products", tags=["Products"])


@router.get("/{id}", response_model=ProductResponse)
def get_product(
    id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    product = crud_product.get_product_by_id(db, id)

    if not product:
        raise HTTPException(status_code=404)

    return product


@router.get("/", response_model=list[ProductResponse])
def get_products(
    limit: int = 10,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return crud_product.get_products(db, current_user.id, limit)


@router.post("/", response_model=ProductResponse, status_code=201)
def create_product(
    product: Product,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return crud_product.create_product(db, product.name, product.price, current_user.id)


@router.put("/{id}", response_model=ProductResponse)
def update_product(
    id: int,
    product: Product,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    db_product = crud_product.update_product(db, id, product.name, product.price)

    if not db_product:
        raise HTTPException(status_code=404, detail="Product not found")

    return db_product


@router.delete("/{id}", status_code=204)
def delete_product(
    id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_admin_user),
):
    db_product = crud_product.delete_product(db, id)

    if not db_product:
        raise HTTPException(status_code=404, detail="Product not found")
