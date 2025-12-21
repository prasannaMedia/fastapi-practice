from sqlalchemy import Column, Integer, String, Float, Date, ForeignKey
from sqlalchemy.orm import relationship
from database import Base

class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), index=True)
    email = Column(String(100), unique=True, index=True)
    
    # Relationship: One user (agent) can have many sales
    sales = relationship("Sale", back_populates="agent")


class Product(Base):
    __tablename__ = "products"
    
    id = Column(Integer, primary_key=True, index=True)
    product_id = Column(String(50), unique=True, index=True)  # e.g., "P101"
    product_name = Column(String(200), index=True)  # e.g., "Aurora Tablet 12"
    
    # Relationship: One product can be in many sales
    sales = relationship("Sale", back_populates="product")


class Sale(Base):
    __tablename__ = "sales"
    
    id = Column(Integer, primary_key=True, index=True)
    sale_id = Column(String(50), unique=True, index=True)  # e.g., "S00149"
    date = Column(Date)
    region = Column(String(50))  # e.g., "West"
    units = Column(Integer)
    unit_price = Column(Float)
    total_sale = Column(Float)
    
    # Foreign Keys
    product_id = Column(Integer, ForeignKey("products.id"))
    agent_id = Column(Integer, ForeignKey("users.id"))
    
    # Relationships
    product = relationship("Product", back_populates="sales")
    agent = relationship("User", back_populates="sales")