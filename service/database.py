import psycopg2
import os
from dotenv import load_dotenv

load_dotenv()

def get_db_connection():
    return psycopg2.connect(
        host=os.getenv("DB_HOST", "localhost"),
        database=os.getenv("DB_NAME", "bsky_summarizer"),
        user=os.getenv("DB_USER", "admin"),
        password=os.getenv("DB_PASSWORD", "password123")
    )

def save_post_and_rating(post_data, topics):
    conn = get_db_connection()
    cur = conn.cursor()
    try:
        # 1. Insert Post
        cur.execute("""
            INSERT INTO post (id, url, author_handle, author_icon_url, content, media_json, created_at)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
            ON CONFLICT (id) DO NOTHING;
        """, (
            post_data['id'], post_data['url'], post_data['handle'], 
            post_data['icon'], post_data['text'], post_data['media'], post_data['date']
        ))

        # 2. Insert Default Ratings (Score 10) for each topic
        for topic in topics:
            cur.execute("""
                INSERT INTO rating (post_id, topic_name, user_id, score)
                VALUES (%s, %s, %s, 10)
                ON CONFLICT DO NOTHING;
            """, (post_data['id'], topic['name'], topic['user_id']))
            
        conn.commit()
    except Exception as e:
        print(f"Error saving to DB: {e}")
        conn.rollback()
    finally:
        cur.close()
        conn.close()