from fastapi import APIRouter, Depends,HTTPException
from sqlalchemy.orm import Session
from database import get_db
from routers.auth import get_current_user

import models, schemas

router=APIRouter(
    prefix="/users",
    tags=["users"],
    dependencies=[Depends(get_current_user)]
)

@router.post("/")
def create_user(user:schemas.UserCreate,db:Session=Depends(get_db) ):    
    try:
        db_user=models.User(name=user.name,email=user.email)
        db.add(db_user)
        db.commit()
        db.refresh(db_user)
        return db_user
    except Exception as e:
        print("Internal error",e)
        
            
@router.get("/")
def get_all_users(db:Session=Depends(get_db)):
    try:
        users=db.query(models.User).all()
        return users
    
    except Exception as e:
        print("Internal error",e)
        
        
@router.get("/{user_id}")
def get_user(user_id:int,db:Session=Depends(get_db)):
    
    try:
        user=db.query(models.User).filter(models.User.id==user_id).first()
        if not user:
            raise HTTPException(status_code=404, detail="User not found")
        return user

    except Exception as e:
        print("Internal error",e)
        
@router.put("/user/{user_id}")
def update_user(user_id:int, user:schemas.UserCreate,db:Session=Depends(get_db)):
    db_user=db.query(models.User).filter(models.User.id==user_id).first()
    
    if not db_user:
        raise HTTPException(status_code=404, detail="User not found")
    db_user.name=user.name
    db_user.email=user.email
    db.commit()
    db.refresh(db_user)
    return db_user


@router.delete("/{user_id}")
def delete_user(user_id:int,db:Session=Depends(get_db)):     
    
    db_user=db.query(models.User).filter(models.User.id==user_id).first()
    
    if not db_user:
        raise HTTPException(status_code=404, detail="User not found")
    
    db.delete(db_user)
    db.commit()
    
    return {"message":"User deleted"} 




@router.get("/stats/total")

def get_total_users(db:Session=Depends(get_db)):
    
    count=db.query(models.User).count()
    
    return count
