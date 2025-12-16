from fastapi import FastAPI, Depends,HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import text
from database import SessionLocal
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

def get_total_users(db:Session=Depends(get_db)):
    
    count=db.query(models.User).count()
    
    return count