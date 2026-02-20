from sqlalchemy.orm import Session
from models.product import Product


def get_products(db: Session, user_id: int, limit: int):
    return db.query(Product).filter(Product.user_id == user_id).limit(limit).all()


def get_product_by_id(db: Session, product_id: int):
    return db.query(Product).filter(Product.id == product_id).first()


def create_product(db: Session, name: str, price: int, user_id: int):
    new_product = Product(name=name, price=price, user_id=user_id)
    db.add(new_product)
    db.commit()
    db.refresh(new_product)
    return new_product


def update_product(db: Session, product_id: int, name: str, price: int):
    db_product = get_product_by_id(db, product_id)

    if not db_product:
        return None

    db_product.name = name
    db_product.price = price

    db.commit()
    db.refresh(db_product)

    return db_product


def delete_product(db: Session, product_id: int):
    db_product = get_product_by_id(db, product_id)

    if not db_product:
        return None

    db.delete(db_product)
    db.commit()

    return db_product
