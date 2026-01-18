from atproto import Client
import os

def fetch_timeline():
    client = Client()
    client.login(os.getenv("BSKY_HANDLE"), os.getenv("BSKY_PASSWORD"))
    
    # Fetch the timeline
    # TODO: I have the impression that this does not use the Bluesky cursor we introduced
    # in the project description. But it can be as easy as stopping when a post is already
    # in the DB.
    timeline = client.get_timeline(limit=50)
    processed_posts = []

    for feed_view in timeline.feed:
        post = feed_view.post
        record = post.record
        
        # Prepare data for DB
        processed_posts.append({
            'id': post.uri,
            'url': f"https://bsky.app/profile/{post.author.handle}/post/{post.uri.split('/')[-1]}",
            'handle': post.author.handle,
            'icon': post.author.avatar,
            'text': record.text,
            'media': None, # Simplification: could parse images here
            'date': record.created_at
        })
    
    return processed_posts