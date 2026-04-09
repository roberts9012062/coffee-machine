import psycopg2
import os

db_params = {
    'host': '192.168.6.58',
    'port': 5438,
    'database': 'kg-db',
    'user': 'bbsx123',
    'password': 'mateng321'
}

sql_commands = """
-- 更新用户表，添加头像字段
ALTER TABLE users ADD COLUMN IF NOT EXISTS avatar VARCHAR(255);

-- 更新评价表，添加图片和点赞数字段
ALTER TABLE reviews ADD COLUMN IF NOT EXISTS images TEXT;
ALTER TABLE reviews ADD COLUMN IF NOT EXISTS likes_count INTEGER DEFAULT 0;

-- 创建评价点赞表
CREATE TABLE IF NOT EXISTS review_likes (
    id SERIAL PRIMARY KEY,
    user_id INTEGER REFERENCES users(id) ON DELETE CASCADE,
    review_id INTEGER REFERENCES reviews(id) ON DELETE CASCADE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    UNIQUE(user_id, review_id)
);
"""

try:
    conn = psycopg2.connect(**db_params)
    conn.autocommit = True
    cursor = conn.cursor()
    print("Executing schema updates...")
    cursor.execute(sql_commands)
    print("Schema updated successfully.")
    cursor.close()
    conn.close()
except Exception as e:
    print(f"Error: {e}")
