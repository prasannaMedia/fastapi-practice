from pydantic import BaseModel

class UserBase(BaseModel):
    name: str
    email: str
    
    
class UserCreate(UserBase):
    pass


class UserResponse(UserBase):
    id: int
    
    class Config:
        from_attributes = True


# Product Schemas
class ProductBase(BaseModel):
    product_id: str
    product_name: str


class ProductCreate(ProductBase):
    pass


class ProductResponse(ProductBase):
    id: int
    
    class Config:
        from_attributes = True


# Sale Schemas
class SaleBase(BaseModel):
    sale_id: str
    date: date
    region: str
    units: int
    unit_price: float
    total_sale: float
    product_id: int
    agent_id: int


class SaleCreate(SaleBase):
    pass


class SaleResponse(SaleBase):
    id: int
    
    class Config:
        from_attributes = True


# Advanced Schemas with joined data
class SaleWithDetails(BaseModel):
    id: int
    sale_id: str
    date: date
    region: str
    units: int
    unit_price: float
    total_sale: float
    product_name: str
    agent_name: str
    
    class Config:
        from_attributes = True


class AgentSalesReport(BaseModel):
    agent_id: int
    agent_name: str
    agent_email: str
    total_sales_count: int
    total_revenue: float
    total_units_sold: int
    
    class Config:
        from_attributes = True


class ProductSalesReport(BaseModel):
    product_id: int
    product_code: str
    product_name: str
    total_sales_count: int
    total_revenue: float
    total_units_sold: int
    
    class Config:
        from_attributes = True


class RegionalSalesReport(BaseModel):
    region: str
    total_sales_count: int
    total_revenue: float
    total_units_sold: int
    
    class Config:
        from_attributes = True
