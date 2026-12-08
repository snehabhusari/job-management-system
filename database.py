
import psycopg

DATABASE_URL = "postgresql://postgres:Sneha123@localhost:5432/job_management"

def get_connection():
    return psycopg.connect(DATABASE_URL)

def create_candidates_table():
    conn = get_connection()

    try:
        with conn.cursor() as cur:
            cur.execute("""
                CREATE TABLE IF NOT EXISTS candidates (
                    id SERIAL PRIMARY KEY,
                    name VARCHAR(100) NOT NULL,
                    email VARCHAR(150) UNIQUE NOT NULL,
                    phone VARCHAR(15),
                    skills TEXT,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                );
            """)
        conn.commit()
        print("Candidates table created successfully!")

    finally:
        conn.close()
