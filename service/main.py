import time
from apscheduler.schedulers.background import BackgroundScheduler
from fetcher import fetch_timeline
from database import save_post_and_rating, get_db_connection

def job():
    print("Fetching new posts...")
    posts = fetch_timeline()
    
    # Get topics from DB to assign scores
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("SELECT name, user_id FROM topic")
    topics = [{'name': r[0], 'user_id': r[1]} for r in cur.fetchall()]
    cur.close()
    conn.close()

    for post in posts:
        save_post_and_rating(post, topics)
    print(f"Done. Processed {len(posts)} posts.")

if __name__ == "__main__":
    scheduler = BackgroundScheduler()
    scheduler.add_job(job, 'interval', minutes=30) # Check every 30 mins
    scheduler.start()
    
    # Run once on startup
    job()

    try:
        while True:
            time.sleep(1)
    except (KeyboardInterrupt, SystemExit):
        scheduler.shutdown()