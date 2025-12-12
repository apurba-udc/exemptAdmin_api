from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from typing import List, Optional
from datetime import timedelta, datetime
import base64

from database import get_db, ExemptList, engine, Base
from schemas import (
    ExemptListCreate, 
    ExemptListUpdate, 
    ExemptListResponse, 
    UserLogin, 
    Token
)
from auth import (
    authenticate_user, 
    create_access_token, 
    get_current_user, 
    require_admin,
    ACCESS_TOKEN_EXPIRE_MINUTES
)

# Create tables
Base.metadata.create_all(bind=engine)

# Initialize FastAPI app
app = FastAPI(
    title="Exempt List Management API",
    description="API for managing exempt vehicle registrations with MSSQL backend",
    version="1.0.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure appropriately for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Authentication endpoints
@app.post("/auth/login", response_model=Token)
async def login(user_credentials: UserLogin):
    """Login endpoint to get JWT token"""
    user = authenticate_user(user_credentials.username, user_credentials.password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": user["username"]}, expires_delta=access_token_expires
    )
    return {"access_token": access_token, "token_type": "bearer"}

# CRUD Endpoints

@app.post("/exempt-list/", response_model=ExemptListResponse, status_code=status.HTTP_201_CREATED)
async def create_exempt_entry(
    exempt_data: ExemptListCreate,
    db: Session = Depends(get_db),
    current_user: dict = Depends(require_admin)
):
    """Create a new exempt list entry (Admin only)"""
    try:
        # Convert base64 image to binary if provided
        pic_binary = None
        if exempt_data.PIC:
            try:
                pic_binary = base64.b64decode(exempt_data.PIC)
            except Exception:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Invalid base64 image format"
                )
        
        db_exempt = ExemptList(
            REG_NUMBER=exempt_data.REG_NUMBER,
            OWNER_NAME=exempt_data.OWNER_NAME,
            OWNER_GROUP=exempt_data.OWNER_GROUP,
            REFERENCE=exempt_data.REFERENCE,
            CONTACT_NUMBER=exempt_data.CONTACT_NUMBER,
            APPROVED_BY=exempt_data.APPROVED_BY,
            COMMENTS=exempt_data.COMMENTS,
            PIC=pic_binary,
            SUSPENDED=exempt_data.SUSPENDED,
            DATE_CREATED=exempt_data.DATE_CREATED
        )
        
        db.add(db_exempt)
        db.commit()
        db.refresh(db_exempt)
        
        return ExemptListResponse.from_orm_with_pic(db_exempt)
        
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Registration number already exists"
        )

@app.get("/exempt-list/", response_model=List[ExemptListResponse])
async def get_all_exempt_entries(
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    """Get all exempt list entries"""
    entries = db.query(ExemptList).all()
    return [ExemptListResponse.from_orm_with_pic(entry) for entry in entries]

@app.get("/exempt-list/reg/{reg_number}", response_model=ExemptListResponse)
async def get_exempt_entry_by_reg(
    reg_number: str,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    """Get exempt list entry by registration number"""
    entry = db.query(ExemptList).filter(ExemptList.REG_NUMBER == reg_number).first()
    if not entry:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Registration number not found"
        )
    return ExemptListResponse.from_orm_with_pic(entry)

@app.get("/exempt-list/group/{owner_group}", response_model=List[ExemptListResponse])
async def get_exempt_entries_by_group(
    owner_group: str,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    """Get exempt list entries by owner group"""
    entries = db.query(ExemptList).filter(ExemptList.OWNER_GROUP == owner_group).all()
    return [ExemptListResponse.from_orm_with_pic(entry) for entry in entries]

@app.get("/exempt-list/suspended/{is_suspended}", response_model=List[ExemptListResponse])
async def get_exempt_entries_by_suspended_status(
    is_suspended: bool,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    """Get exempt list entries by suspended status"""
    entries = db.query(ExemptList).filter(ExemptList.SUSPENDED == is_suspended).all()
    return [ExemptListResponse.from_orm_with_pic(entry) for entry in entries]

@app.put("/exempt-list/{reg_number}", response_model=ExemptListResponse)
async def update_exempt_entry(
    reg_number: str,
    exempt_data: ExemptListUpdate,
    db: Session = Depends(get_db),
    current_user: dict = Depends(require_admin)
):
    """Update exempt list entry by registration number (Admin only)"""
    entry = db.query(ExemptList).filter(ExemptList.REG_NUMBER == reg_number).first()
    if not entry:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Registration number not found"
        )
    
    # Update only provided fields
    update_data = exempt_data.dict(exclude_unset=True)
    
    # Handle image update
    if "PIC" in update_data:
        if update_data["PIC"]:
            try:
                update_data["PIC"] = base64.b64decode(update_data["PIC"])
            except Exception:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Invalid base64 image format"
                )
        else:
            update_data["PIC"] = None
    
    for field, value in update_data.items():
        setattr(entry, field, value)
    
    db.commit()
    db.refresh(entry)
    
    return ExemptListResponse.from_orm_with_pic(entry)

@app.delete("/exempt-list/{reg_number}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_exempt_entry(
    reg_number: str,
    db: Session = Depends(get_db),
    current_user: dict = Depends(require_admin)
):
    """Delete exempt list entry by registration number (Admin only)"""
    entry = db.query(ExemptList).filter(ExemptList.REG_NUMBER == reg_number).first()
    if not entry:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Registration number not found"
        )
    
    db.delete(entry)
    db.commit()

# Health check endpoint
@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "message": "Exempt List API is running"}

# Root endpoint with API info
@app.get("/")
async def root():
    """Root endpoint with API information"""
    return {
        "message": "Exempt List Management API",
        "version": "1.0.0",
        "endpoints": {
            "login": "/auth/login",
            "create": "/exempt-list/",
            "get_all": "/exempt-list/",
            "get_by_reg": "/exempt-list/reg/{reg_number}",
            "get_by_group": "/exempt-list/group/{owner_group}",
            "get_by_suspended": "/exempt-list/suspended/{is_suspended}",
            "update": "/exempt-list/{reg_number}",
            "delete": "/exempt-list/{reg_number}",
            "health": "/health"
        }
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=2000)
