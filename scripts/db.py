"""Shared MySQL configuration for the dashboard and import tools."""
import os
from pathlib import Path

from dotenv import load_dotenv
from sqlalchemy import URL, create_engine

ROOT = Path(__file__).resolve().parents[1]


def make_engine():
    load_dotenv(ROOT / ".env")
    user = os.getenv("DB_USER")
    password = os.getenv("DB_PASSWORD")
    if not user or not password:
        raise ValueError("Set DB_USER and DB_PASSWORD in .env or your environment.")
    return create_engine(
        URL.create(
            "mysql+pymysql",
            username=user,
            password=password,
            host=os.getenv("DB_HOST", "127.0.0.1"),
            port=int(os.getenv("DB_PORT", "3306")),
            database=os.getenv("DB_NAME", "ecommerce_analytics"),
            query={"charset": "utf8mb4"},
        ),
        pool_pre_ping=True,
    )
