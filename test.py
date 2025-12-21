from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import text, func
from database import SessionLocal
from typing import List
from datetime import date
import models, schemas

app = FastAPI()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/health/db")
def db_health(db: Session = Depends(get_db)):
    try:
        db.execute(text("SELECT 1"))
        return {"status": "Database connected successfully!"}
    except Exception as e:
        return {"status": "Database connection failed", "error": str(e)}
    
    
@app.post("/users")
def create_user(user:schemas.UserCreate,db:Session=Depends(get_db)):    
    try:
        db_user=models.User(name=user.name,email=user.email)
        db.add(db_user)
        db.commit()
        db.refresh(db_user)
        return db_user
    except Exception as e:
        print("Internal error",e)
        
        
    
@app.get("/users")
def get_all_users(db:Session=Depends(get_db)):
    try:
        users=db.query(models.User).all()
        return users
    
    except Exception as e:
        print("Internal error",e)
        
        

@app.get("/users/{user_id}")
def get_user(user_id:int,db:Session=Depends(get_db)):
    
    try:
        user=db.query(models.User).filter(models.User.id==user_id).first()
        if not user:
            raise HTTPException(status_code=404, detail="User not found")
        return user

    except Exception as e:
        print("Internal error",e)
        

@app.put("/user/{user_id}")
def update_user(user_id:int, user:schemas.UserCreate,db:Session=Depends(get_db)):
    db_user=db.query(models.User).filter(models.User.id==user_id).first()
    
    if not db_user:
        raise HTTPException(status_code=404, detail="User not found")
    db_user.name=user.name
    db_user.email=user.email
    db.commit()
    db.refresh(db_user)
    return db_user



@app.delete("/users/{user_id}")
def delete_user(user_id:int,db:Session=Depends(get_db)):     
    
    db_user=db.query(models.User).filter(models.User.id==user_id).first()
    
    if not db_user:
        raise HTTPException(status_code=404, detail="User not found")
    
    db.delete(db_user)
    db.commit()
    
    return {"message":"User deleted"} 


@app.get("/stats/total")
def get_total_users(db: Session = Depends(get_db)):
    count = db.query(models.User).count()
    return count


# ==================== PRODUCT ROUTES ====================

@app.post("/products", response_model=schemas.ProductResponse)
def create_product(product: schemas.ProductCreate, db: Session = Depends(get_db)):
    """Create a new product"""
    try:
        # Check if product_id already exists
        existing = db.query(models.Product).filter(
            models.Product.product_id == product.product_id
        ).first()
        if existing:
            raise HTTPException(status_code=400, detail="Product ID already exists")
        
        db_product = models.Product(
            product_id=product.product_id,
            product_name=product.product_name
        )
        db.add(db_product)
        db.commit()
        db.refresh(db_product)
        return db_product
    except HTTPException:
        raise
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=f"Error creating product: {str(e)}")


@app.get("/products", response_model=List[schemas.ProductResponse])
def get_all_products(db: Session = Depends(get_db)):
    """Get all products"""
    try:
        products = db.query(models.Product).all()
        return products
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error fetching products: {str(e)}")


@app.get("/products/{product_id}", response_model=schemas.ProductResponse)
def get_product(product_id: int, db: Session = Depends(get_db)):
    """Get a specific product by ID"""
    try:
        product = db.query(models.Product).filter(models.Product.id == product_id).first()
        if not product:
            raise HTTPException(status_code=404, detail="Product not found")
        return product
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error fetching product: {str(e)}")


# ==================== SALE ROUTES ====================

@app.post("/sales", response_model=schemas.SaleResponse)
def create_sale(sale: schemas.SaleCreate, db: Session = Depends(get_db)):
    """Create a new sale - demonstrates foreign key relationships"""
    try:
        # Validate that product exists
        product = db.query(models.Product).filter(models.Product.id == sale.product_id).first()
        if not product:
            raise HTTPException(status_code=404, detail=f"Product with id {sale.product_id} not found")
        
        # Validate that agent (user) exists
        agent = db.query(models.User).filter(models.User.id == sale.agent_id).first()
        if not agent:
            raise HTTPException(status_code=404, detail=f"Agent with id {sale.agent_id} not found")
        
        # Check if sale_id already exists
        existing = db.query(models.Sale).filter(models.Sale.sale_id == sale.sale_id).first()
        if existing:
            raise HTTPException(status_code=400, detail="Sale ID already exists")
        
        db_sale = models.Sale(
            sale_id=sale.sale_id,
            date=sale.date,
            region=sale.region,
            units=sale.units,
            unit_price=sale.unit_price,
            total_sale=sale.total_sale,
            product_id=sale.product_id,
            agent_id=sale.agent_id
        )
        db.add(db_sale)
        db.commit()
        db.refresh(db_sale)
        return db_sale
    except HTTPException:
        raise
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=f"Error creating sale: {str(e)}")


@app.get("/sales", response_model=List[schemas.SaleResponse])
def get_all_sales(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """Get all sales with pagination"""
    try:
        sales = db.query(models.Sale).offset(skip).limit(limit).all()
        return sales
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error fetching sales: {str(e)}")


@app.get("/sales/{sale_id}", response_model=schemas.SaleResponse)
def get_sale(sale_id: int, db: Session = Depends(get_db)):
    """Get a specific sale by ID"""
    try:
        sale = db.query(models.Sale).filter(models.Sale.id == sale_id).first()
        if not sale:
            raise HTTPException(status_code=404, detail="Sale not found")
        return sale
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error fetching sale: {str(e)}")


# ==================== JOINED ROUTES (ADVANCED) ====================

@app.get("/sales/detailed/all", response_model=List[schemas.SaleWithDetails])
def get_sales_with_details(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """
    Get all sales with product and agent details - demonstrates JOIN operations
    This shows how to combine data from multiple tables
    """
    try:
        sales = db.query(
            models.Sale.id,
            models.Sale.sale_id,
            models.Sale.date,
            models.Sale.region,
            models.Sale.units,
            models.Sale.unit_price,
            models.Sale.total_sale,
            models.Product.product_name,
            models.User.name.label('agent_name')
        ).join(
            models.Product, models.Sale.product_id == models.Product.id
        ).join(
            models.User, models.Sale.agent_id == models.User.id
        ).offset(skip).limit(limit).all()
        
        return [
            {
                "id": sale.id,
                "sale_id": sale.sale_id,
                "date": sale.date,
                "region": sale.region,
                "units": sale.units,
                "unit_price": sale.unit_price,
                "total_sale": sale.total_sale,
                "product_name": sale.product_name,
                "agent_name": sale.agent_name
            }
            for sale in sales
        ]
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error fetching sales details: {str(e)}")


@app.get("/agents/{agent_id}/sales-report", response_model=schemas.AgentSalesReport)
def get_agent_sales_report(agent_id: int, db: Session = Depends(get_db)):
    """
    Get comprehensive sales report for a specific agent
    Demonstrates aggregation functions (SUM, COUNT) with JOINs
    """
    try:
        # First check if agent exists
        agent = db.query(models.User).filter(models.User.id == agent_id).first()
        if not agent:
            raise HTTPException(status_code=404, detail="Agent not found")
        
        # Aggregate sales data
        report = db.query(
            models.User.id.label('agent_id'),
            models.User.name.label('agent_name'),
            models.User.email.label('agent_email'),
            func.count(models.Sale.id).label('total_sales_count'),
            func.sum(models.Sale.total_sale).label('total_revenue'),
            func.sum(models.Sale.units).label('total_units_sold')
        ).join(
            models.Sale, models.User.id == models.Sale.agent_id
        ).filter(
            models.User.id == agent_id
        ).group_by(
            models.User.id
        ).first()
        
        if not report or report.total_sales_count == 0:
            return {
                "agent_id": agent.id,
                "agent_name": agent.name,
                "agent_email": agent.email,
                "total_sales_count": 0,
                "total_revenue": 0.0,
                "total_units_sold": 0
            }
        
        return {
            "agent_id": report.agent_id,
            "agent_name": report.agent_name,
            "agent_email": report.agent_email,
            "total_sales_count": report.total_sales_count,
            "total_revenue": float(report.total_revenue or 0),
            "total_units_sold": int(report.total_units_sold or 0)
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error generating agent report: {str(e)}")


@app.get("/agents/sales-reports/all", response_model=List[schemas.AgentSalesReport])
def get_all_agents_sales_report(db: Session = Depends(get_db)):
    """
    Get sales report for ALL agents - great for performance comparison
    Demonstrates GROUP BY with multiple agents
    """
    try:
        reports = db.query(
            models.User.id.label('agent_id'),
            models.User.name.label('agent_name'),
            models.User.email.label('agent_email'),
            func.count(models.Sale.id).label('total_sales_count'),
            func.sum(models.Sale.total_sale).label('total_revenue'),
            func.sum(models.Sale.units).label('total_units_sold')
        ).outerjoin(
            models.Sale, models.User.id == models.Sale.agent_id
        ).group_by(
            models.User.id
        ).order_by(
            func.sum(models.Sale.total_sale).desc()
        ).all()
        
        return [
            {
                "agent_id": report.agent_id,
                "agent_name": report.agent_name,
                "agent_email": report.agent_email,
                "total_sales_count": report.total_sales_count or 0,
                "total_revenue": float(report.total_revenue or 0),
                "total_units_sold": int(report.total_units_sold or 0)
            }
            for report in reports
        ]
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error generating agents report: {str(e)}")


@app.get("/products/{product_id}/sales-report", response_model=schemas.ProductSalesReport)
def get_product_sales_report(product_id: int, db: Session = Depends(get_db)):
    """
    Get comprehensive sales report for a specific product
    Shows product performance metrics
    """
    try:
        # First check if product exists
        product = db.query(models.Product).filter(models.Product.id == product_id).first()
        if not product:
            raise HTTPException(status_code=404, detail="Product not found")
        
        # Aggregate sales data for this product
        report = db.query(
            models.Product.id.label('product_id'),
            models.Product.product_id.label('product_code'),
            models.Product.product_name,
            func.count(models.Sale.id).label('total_sales_count'),
            func.sum(models.Sale.total_sale).label('total_revenue'),
            func.sum(models.Sale.units).label('total_units_sold')
        ).join(
            models.Sale, models.Product.id == models.Sale.product_id
        ).filter(
            models.Product.id == product_id
        ).group_by(
            models.Product.id
        ).first()
        
        if not report or report.total_sales_count == 0:
            return {
                "product_id": product.id,
                "product_code": product.product_id,
                "product_name": product.product_name,
                "total_sales_count": 0,
                "total_revenue": 0.0,
                "total_units_sold": 0
            }
        
        return {
            "product_id": report.product_id,
            "product_code": report.product_code,
            "product_name": report.product_name,
            "total_sales_count": report.total_sales_count,
            "total_revenue": float(report.total_revenue or 0),
            "total_units_sold": int(report.total_units_sold or 0)
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error generating product report: {str(e)}")


@app.get("/products/sales-reports/all", response_model=List[schemas.ProductSalesReport])
def get_all_products_sales_report(db: Session = Depends(get_db)):
    """
    Get sales report for ALL products - identify best sellers
    Demonstrates advanced aggregation with ordering
    """
    try:
        reports = db.query(
            models.Product.id.label('product_id'),
            models.Product.product_id.label('product_code'),
            models.Product.product_name,
            func.count(models.Sale.id).label('total_sales_count'),
            func.sum(models.Sale.total_sale).label('total_revenue'),
            func.sum(models.Sale.units).label('total_units_sold')
        ).outerjoin(
            models.Sale, models.Product.id == models.Sale.product_id
        ).group_by(
            models.Product.id
        ).order_by(
            func.sum(models.Sale.total_sale).desc()
        ).all()
        
        return [
            {
                "product_id": report.product_id,
                "product_code": report.product_code,
                "product_name": report.product_name,
                "total_sales_count": report.total_sales_count or 0,
                "total_revenue": float(report.total_revenue or 0),
                "total_units_sold": int(report.total_units_sold or 0)
            }
            for report in reports
        ]
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error generating products report: {str(e)}")


@app.get("/sales/by-region/report", response_model=List[schemas.RegionalSalesReport])
def get_regional_sales_report(db: Session = Depends(get_db)):
    """
    Get sales report grouped by region
    Demonstrates GROUP BY on non-foreign key columns
    """
    try:
        reports = db.query(
            models.Sale.region,
            func.count(models.Sale.id).label('total_sales_count'),
            func.sum(models.Sale.total_sale).label('total_revenue'),
            func.sum(models.Sale.units).label('total_units_sold')
        ).group_by(
            models.Sale.region
        ).order_by(
            func.sum(models.Sale.total_sale).desc()
        ).all()
        
        return [
            {
                "region": report.region,
                "total_sales_count": report.total_sales_count,
                "total_revenue": float(report.total_revenue or 0),
                "total_units_sold": int(report.total_units_sold or 0)
            }
            for report in reports
        ]
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error generating regional report: {str(e)}")


@app.get("/sales/by-region/{region}", response_model=List[schemas.SaleWithDetails])
def get_sales_by_region(region: str, db: Session = Depends(get_db)):
    """
    Get all sales for a specific region with full details
    Demonstrates filtering with JOINs
    """
    try:
        sales = db.query(
            models.Sale.id,
            models.Sale.sale_id,
            models.Sale.date,
            models.Sale.region,
            models.Sale.units,
            models.Sale.unit_price,
            models.Sale.total_sale,
            models.Product.product_name,
            models.User.name.label('agent_name')
        ).join(
            models.Product, models.Sale.product_id == models.Product.id
        ).join(
            models.User, models.Sale.agent_id == models.User.id
        ).filter(
            models.Sale.region == region
        ).all()
        
        return [
            {
                "id": sale.id,
                "sale_id": sale.sale_id,
                "date": sale.date,
                "region": sale.region,
                "units": sale.units,
                "unit_price": sale.unit_price,
                "total_sale": sale.total_sale,
                "product_name": sale.product_name,
                "agent_name": sale.agent_name
            }
            for sale in sales
        ]
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error fetching regional sales: {str(e)}")


@app.get("/sales/date-range")
def get_sales_by_date_range(start_date: date, end_date: date, db: Session = Depends(get_db)):
    """
    Get sales within a date range - demonstrates date filtering with JOINs
    Example: /sales/date-range?start_date=2024-01-01&end_date=2024-12-31
    """
    try:
        sales = db.query(
            models.Sale.id,
            models.Sale.sale_id,
            models.Sale.date,
            models.Sale.region,
            models.Sale.units,
            models.Sale.unit_price,
            models.Sale.total_sale,
            models.Product.product_name,
            models.User.name.label('agent_name')
        ).join(
            models.Product, models.Sale.product_id == models.Product.id
        ).join(
            models.User, models.Sale.agent_id == models.User.id
        ).filter(
            models.Sale.date >= start_date,
            models.Sale.date <= end_date
        ).all()
        
        return [
            {
                "id": sale.id,
                "sale_id": sale.sale_id,
                "date": sale.date.isoformat(),
                "region": sale.region,
                "units": sale.units,
                "unit_price": sale.unit_price,
                "total_sale": sale.total_sale,
                "product_name": sale.product_name,
                "agent_name": sale.agent_name
            }
            for sale in sales
        ]
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error fetching sales by date: {str(e)}")


@app.get("/analytics/top-agents")
def get_top_performing_agents(limit: int = 5, db: Session = Depends(get_db)):
    """
    Get top performing agents by revenue
    Demonstrates LIMIT with ORDER BY and aggregation
    """
    try:
        top_agents = db.query(
            models.User.id,
            models.User.name,
            models.User.email,
            func.count(models.Sale.id).label('sales_count'),
            func.sum(models.Sale.total_sale).label('total_revenue')
        ).join(
            models.Sale, models.User.id == models.Sale.agent_id
        ).group_by(
            models.User.id
        ).order_by(
            func.sum(models.Sale.total_sale).desc()
        ).limit(limit).all()
        
        return [
            {
                "agent_id": agent.id,
                "agent_name": agent.name,
                "agent_email": agent.email,
                "sales_count": agent.sales_count,
                "total_revenue": float(agent.total_revenue or 0)
            }
            for agent in top_agents
        ]
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error fetching top agents: {str(e)}")


@app.get("/analytics/top-products")
def get_top_selling_products(limit: int = 5, db: Session = Depends(get_db)):
    """
    Get top selling products by units sold
    Demonstrates multiple aggregation metrics
    """
    try:
        top_products = db.query(
            models.Product.id,
            models.Product.product_id,
            models.Product.product_name,
            func.count(models.Sale.id).label('sales_count'),
            func.sum(models.Sale.units).label('units_sold'),
            func.sum(models.Sale.total_sale).label('total_revenue')
        ).join(
            models.Sale, models.Product.id == models.Sale.product_id
        ).group_by(
            models.Product.id
        ).order_by(
            func.sum(models.Sale.units).desc()
        ).limit(limit).all()
        
        return [
            {
                "product_id": product.id,
                "product_code": product.product_id,
                "product_name": product.product_name,
                "sales_count": product.sales_count,
                "units_sold": int(product.units_sold or 0),
                "total_revenue": float(product.total_revenue or 0)
            }
            for product in top_products
        ]
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error fetching top products: {str(e)}")