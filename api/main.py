from fastapi import FastAPI, Depends, Query
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from typing import List, Optional
from . import models, schemas
from .database import SessionLocal

app = FastAPI()

# Add this block:
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"], # Your frontend URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Dependency to get DB session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/posts", response_model=List[schemas.PostWithRating])
def get_posts(
    topic: str, # Make topic required for now to simplify
    min_score: int = Query(1, ge=1, le=10),
    limit: int = 50,
    db: Session = Depends(get_db)
):
    # Join Post and Rating tables
    results = db.query(models.Post, models.Rating.score).join(
        models.Rating, models.Post.id == models.Rating.post_id
    ).filter(
        models.Rating.topic_name == topic,
        models.Rating.score >= min_score
    ).order_by(models.Post.created_at.desc()).limit(limit).all()

    # Flatten the result: Take the Post object and manually inject the score
    output = []
    for post_obj, score in results:
        post_data = schemas.PostWithRating.model_validate(post_obj)
        post_data.score = score
        output.append(post_data)
        
    return output

@app.put("/ratings/{post_id}/{topic_name}")
def update_rating(post_id: str, topic_name: str, score: int, db: Session = Depends(get_db)):
    rating = db.query(models.Rating).filter(
        models.Rating.post_id == post_id, 
        models.Rating.topic_name == topic_name
    ).first()
    
    if rating:
        rating.score = score
        rating.is_manual = True
        db.commit()
    return {"status": "success"}