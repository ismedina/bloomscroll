from pydantic import BaseModel, ConfigDict
from datetime import datetime
from typing import Optional, List

# Schema for updating a rating
class RatingUpdate(BaseModel):
    score: int

# Schema for the individual rating data
class RatingSchema(BaseModel):
    topic_name: str
    score: int
    is_manual: bool

    model_config = ConfigDict(from_attributes=True)

# Main Post schema sent to the Frontend
class PostWithRating(BaseModel):
    id: str
    url: str
    author_handle: str
    author_icon_url: Optional[str] = None
    content: str
    created_at: datetime
    is_repost: bool = False
    reposted_by: Optional[str] = None
    
    # We'll use this to send the score for the SPECIFIC requested topic
    score: Optional[int] = None 

    model_config = ConfigDict(from_attributes=True)