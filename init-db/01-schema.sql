-- Create Users Table
CREATE TABLE "user" (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    email VARCHAR(255) UNIQUE NOT NULL,
    handle VARCHAR(255) UNIQUE NOT NULL, -- Bluesky handle (e.g., user.bsky.social)
    did VARCHAR(255) UNIQUE,             -- Bluesky Decentralized Identifier
    last_update TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    api_key TEXT                          -- App Password for Bluesky
);

-- Create Posts Table
CREATE TABLE post (
    id VARCHAR(255) PRIMARY KEY,         -- Bluesky URI or CID
    url TEXT NOT NULL,
    author_handle VARCHAR(255) NOT NULL,
    author_icon_url TEXT,
    content TEXT NOT NULL,               -- The actual post text for LLM/UI
    media_json JSONB,                    -- Stores image URLs in a list
    created_at TIMESTAMP WITH TIME ZONE NOT NULL, -- When post was made on Bsky
    indexed_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP -- When we saved it
    is_repost BOOLEAN DEFAULT FALSE
    reposted_by VARCHAR(255)
);

-- Create Topics Table
CREATE TABLE topic (
    name VARCHAR(100),
    user_id INTEGER REFERENCES "user"(id) ON DELETE CASCADE,
    minimum_relevance INTEGER CHECK (minimum_relevance BETWEEN 1 AND 10),
    PRIMARY KEY (name, user_id)
);

-- Create Ratings Table
CREATE TABLE rating (
    post_id VARCHAR(255) REFERENCES post(id) ON DELETE CASCADE,
    topic_name VARCHAR(100),
    user_id INTEGER,
    score INTEGER CHECK (score BETWEEN 1 AND 10),
    is_manual BOOLEAN DEFAULT FALSE,      -- Flag for UI manual overrides
    FOREIGN KEY (topic_name, user_id) REFERENCES topic(name, user_id) ON DELETE CASCADE,
    PRIMARY KEY (post_id, topic_name, user_id)
);

-- Indexing for performance (Filtering by score and date will be common)
CREATE INDEX idx_post_created_at ON post(created_at);
CREATE INDEX idx_rating_score ON rating(score);