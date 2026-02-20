from sqlalchemy import Column, Integer, String, ForeignKey, CheckConstraint
from core.database import Base


class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    price = Column(Integer, nullable=False)
    user_id = Column(Integer, ForeignKey("users.id"))
    __table_args__ = (CheckConstraint("price > 0", name="check_price_positive"),)
