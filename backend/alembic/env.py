
import os
import sys
from logging.config import fileConfig
from pathlib import Path
from sqlalchemy.engine import make_url

from alembic import context
from sqlalchemy import engine_from_config, pool

# Repository root is D:\GFO; backend is D:\GFO\backend.
REPO_ROOT = Path(__file__).resolve().parents[2]
BACKEND_DIR = REPO_ROOT / "backend"

sys.path.insert(0, str(BACKEND_DIR))

config = context.config

if config.config_file_name is not None:
    fileConfig(config.config_file_name)

# Load the application's SQLAlchemy models and metadata.
from app.config import settings
from app.database import Base
import app.models  # noqa: F401 - register all models with Base

target_metadata = Base.metadata


def get_safe_database_url() -> str:
    """Allow migrations only against the local staging database."""
    url = make_url(settings.DATABASE_URL)

    allowed_hosts = {"localhost", "127.0.0.1", "::1"}

    if url.host not in allowed_hosts or url.database != "ormp_staging":
        raise RuntimeError(
            "Alembic blocked: migrations are allowed only against the "
            "local ormp_staging database. Check backend/.env or your "
            "environment variables. No migration was run."
        )

    return settings.DATABASE_URL


def run_migrations_offline() -> None:
    url = get_safe_database_url()

    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
        compare_type=True,
    )

    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online() -> None:
    url = get_safe_database_url()

    # Override the placeholder URL in alembic.ini with the checked URL.
    section = config.get_section(config.config_ini_section) or {}
    section["sqlalchemy.url"] = url

    connectable = engine_from_config(
        section,
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )

    try:
        with connectable.connect() as connection:
            # Verify the actual connected database as a second safeguard.
            from sqlalchemy import text

            actual = connection.execute(
                text("SELECT current_database(), inet_server_addr()")
            ).one()

            database_name, server_address = actual

            if database_name != "ormp_staging":
                raise RuntimeError(
                    "Alembic blocked: connected database is not ormp_staging."
                )

            if server_address is not None and str(server_address) not in {
                "127.0.0.1",
                "::1",
            }:
                raise RuntimeError(
                    "Alembic blocked: connected server is not local."
                )

            context.configure(
                connection=connection,
                target_metadata=target_metadata,
                compare_type=True,
            )

            with context.begin_transaction():
                context.run_migrations()
    finally:
        connectable.dispose()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
