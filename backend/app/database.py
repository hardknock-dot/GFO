import logging
from typing import Generator, Set
from fastapi import HTTPException, status
from sqlalchemy import create_engine, text
from sqlalchemy.orm import declarative_base, sessionmaker, DeclarativeBase, Session
from app.config import settings

logger = logging.getLogger(__name__)

# Constants for staging database isolation
ALLOWED_LOCAL_HOSTS: Set[str] = {"localhost", "127.0.0.1", "::1"}
ALLOWED_STAGING_DB: str = "ormp_staging"

# Create engine with strict small pool size to fit within Supabase session pooler limits
engine = create_engine(
    settings.DATABASE_URL,
    pool_pre_ping=True,
    pool_size=15,
    max_overflow=15,
    pool_timeout=30,
    pool_recycle=1800,
    connect_args={"prepare_threshold": None}
)

# Configure session factory
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

# Base class for SQLAlchemy 2.x models
class Base(DeclarativeBase):
    pass

# Dependency to provide database session per request
def get_db() -> Generator[Session, None, None]:
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def verify_local_staging_database(db: Session) -> None:
    """
    Fail-closed runtime safeguard.
    Verifies that the provided session connects exclusively to the local staging
    database ('ormp_staging' on localhost/127.0.0.1).
    Checks configured URL (host, database name, dialect) and executes
    a runtime query to verify server IP and database identity.
    Never prints or logs database URLs, passwords, or secrets.
    """
    bind = getattr(db, "get_bind", lambda: None)() if hasattr(db, "get_bind") else getattr(db, "bind", None)
    if not bind:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Database target blocked: missing database bind."
        )

    url = getattr(bind, "url", None)
    if not url:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Database target blocked: unable to determine database connection URL."
        )

    # 1. Verify dialect is PostgreSQL
    dialect_name = getattr(getattr(bind, "dialect", None), "name", None)
    if dialect_name != "postgresql":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Database target blocked: credential export requires local PostgreSQL staging database."
        )

    # 2. Verify configured host is strictly local
    host = url.host
    if not host or str(host).strip().lower() not in ALLOWED_LOCAL_HOSTS:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Database target blocked: remote or production host detected. Credential export is permitted only against local staging on localhost/127.0.0.1."
        )

    # 3. Verify configured database name is strictly ormp_staging
    database = url.database
    if not database or str(database).strip() != ALLOWED_STAGING_DB:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail=f"Database target blocked: target database is not '{ALLOWED_STAGING_DB}'."
        )

    # 4. Verify live connection identity via runtime SQL query
    try:
        row = db.execute(text("SELECT current_database(), inet_server_addr()")).one()
        current_db, server_addr = row[0], row[1]

        if current_db != ALLOWED_STAGING_DB:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail=f"Database target blocked: connected database identity is not '{ALLOWED_STAGING_DB}'."
            )

        if server_addr is not None and str(server_addr) not in {"127.0.0.1", "::1"}:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Database target blocked: connected server address is not local."
            )
    except HTTPException:
        raise
    except Exception as e:
        logger.error("Staging database identity verification failed: %s", type(e).__name__)
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Database target blocked: unable to verify runtime staging database identity."
        )

