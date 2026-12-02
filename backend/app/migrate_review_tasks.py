import sys
import os
from sqlalchemy import text

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.database import engine, Base
import app.models  # Ensures ReviewTask is registered

def run_migrations():
    print("Running ORMP Operational Enhancements & Review Tasks migration...")
    
    with engine.begin() as conn:
        # Ensure users table has all model columns
        print("Ensuring users table has required columns...")
        conn.execute(text("ALTER TABLE users ADD COLUMN IF NOT EXISTS username VARCHAR(100);"))
        conn.execute(text("ALTER TABLE users ADD COLUMN IF NOT EXISTS must_change_password BOOLEAN DEFAULT FALSE;"))
        conn.execute(text("ALTER TABLE users ADD COLUMN IF NOT EXISTS temp_password_expires_at TIMESTAMP NULL;"))
        conn.execute(text("CREATE UNIQUE INDEX IF NOT EXISTS idx_users_username ON users(username) WHERE username IS NOT NULL;"))

        # Widen engineers.level column to hold full level names
        print("Widening engineers.level to VARCHAR(100)...")
        conn.execute(text("ALTER TABLE engineers ALTER COLUMN level TYPE VARCHAR(100);"))

        # Create review_tasks table
        print("Creating review_tasks table if not exists...")
        conn.execute(text("""
            CREATE TABLE IF NOT EXISTS review_tasks (
                task_id UUID PRIMARY KEY,
                company_id UUID NOT NULL REFERENCES companies(company_id) ON DELETE CASCADE,
                engineer_id UUID NOT NULL REFERENCES engineers(engineer_id) ON DELETE CASCADE,
                task_type VARCHAR(50) NOT NULL,
                title VARCHAR(200) NOT NULL,
                description TEXT NULL,
                current_tier VARCHAR(50) NULL,
                proposed_tier VARCHAR(50) NULL,
                eligibility_details TEXT NULL,
                status VARCHAR(30) DEFAULT 'PENDING' NOT NULL,
                reviewed_by UUID NULL REFERENCES users(user_id) ON DELETE SET NULL,
                review_notes TEXT NULL,
                reviewed_at TIMESTAMP NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP NOT NULL,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP NOT NULL
            );
        """))

        # Create indexes
        conn.execute(text("CREATE INDEX IF NOT EXISTS idx_review_tasks_company_id ON review_tasks(company_id);"))
        conn.execute(text("CREATE INDEX IF NOT EXISTS idx_review_tasks_engineer_id ON review_tasks(engineer_id);"))
        conn.execute(text("CREATE INDEX IF NOT EXISTS idx_review_tasks_status ON review_tasks(status);"))
        conn.execute(text("CREATE INDEX IF NOT EXISTS idx_review_tasks_task_type ON review_tasks(task_type);"))

    print("ORMP Operational Enhancements & Review Tasks migration completed successfully.")

if __name__ == "__main__":
    run_migrations()
