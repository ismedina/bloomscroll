from sqlalchemy import Column, String, Integer, DateTime, Boolean, ForeignKey, JSON
from sqlalchemy.orm import relationship, declarative_base

Base = declarative_base()

class Post(Base):
    __tablename__ = "post"
    id = Column(String, primary_key=True)
    url = Column(String)
    author_handle = Column(String)
    author_icon_url = Column(String)
    content = Column(String)
    created_at = Column(DateTime(timezone=True))
    is_repost = Column(Boolean)
    reposted_by = Column(String)
    ratings = relationship("Rating", back_populates="post")

class Rating(Base):
    __tablename__ = "rating"
    post_id = Column(String, ForeignKey("post.id"), primary_key=True)
    topic_name = Column(String, primary_key=True)
    user_id = Column(Integer, primary_key=True)
    score = Column(Integer)
    is_manual = Column(Boolean, default=False)
    post = relationship("Post", back_populates="ratings")