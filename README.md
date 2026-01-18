# bloomscroll

> Makes you bloom instead of doom.

A full-stack application to fetch Bluesky posts, score them based on custom topics, and view them in a minimalistic, filtered feed.

## 🚀 Quick Start Architecture

* **Database:** PostgreSQL (Docker)
* **Background Service:** Python (APScheduler + `atproto`)
* **API:** FastAPI (Python 3.13)
* **Frontend:** Next.js 16 (React + Tailwind CSS)

---

## 1. Prerequisites

* **Docker & Docker Compose**
* **Python 3.13+**
* **Node.js v20.9.0+** (Use `nvm install 20` if needed)
* **Bluesky App Password** (Generated in *Settings > Privacy & Security*)

---

## 2. Installation & Build

### Step A: Database (Docker)

Start the database and pgAdmin first:

```bash
docker compose up -d

```

*Access pgAdmin at `http://localhost:5050` to initialize your tables using the SQL provided in Step 3 of the tutorial.*

### Step B: Python Services (Background & API)

It is recommended to use the same virtual environment for both Python components.

```bash
# From the root directory
cd service
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
# Also install API requirements
pip install fastapi uvicorn sqlalchemy psycopg2-binary

```

### Step C: Frontend

```bash
cd ../frontend
npm install

```

---

## 3. Configuration (`.env`)

Create a `.env` file in **both** the `service/` and `api/` folders (or one in the root and symlink it):

```env
# Bluesky
BSKY_HANDLE="yourname.bsky.social"
BSKY_PASSWORD="xxxx-xxxx-xxxx-xxxx"

# Database
DB_HOST="127.0.0.1"
DB_NAME="bsky_summarizer"
DB_USER="admin"
DB_PASSWORD="password123"

# Email (For Step 4)
EMAIL_USER="your-email@gmail.com"
EMAIL_PASS="your-app-password"
TARGET_EMAIL="recipient@example.com"

```

---

## 4. Running the Application

You will need three terminal tabs open:

### Tab 1: Background Fetcher

This pulls new posts from Bluesky every 30 minutes.

```bash
cd service
source venv/bin/activate
python main.py

```

### Tab 2: FastAPI Backend

This serves the data to your web browser.

```bash
cd api
source ../service/venv/bin/activate
uvicorn main:app --reload --port 8000

```

### Tab 3: Next.js Frontend

The user interface.

```bash
cd frontend
npm run dev

```

---

## 5. Usage

1. Open `http://localhost:3000`.
2. Use the dropdowns to select a **Topic** and a **Minimum Score**.
3. Adjust scores using the dropdown on individual post cards; this will update the database in real-time.

---

### Troubleshooting

* **CORS Errors:** Ensure `api/main.py` has the `CORSMiddleware` configured to allow `http://localhost:3000`.
* **Node Version:** If `npm run dev` fails, verify your version with `node -v`. It must be 20.9.0 or higher.
* **Database Columns:** If the API crashes on a `Column Not Found` error, run the `ALTER TABLE` commands in pgAdmin.

---

**You're all set for today! Would you like me to help you debug any remaining UI tweaks, or are you ready to enjoy your new custom feed?**