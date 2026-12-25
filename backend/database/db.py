import sqlite3
from pathlib import Path


# ==========================================
# DATABASE CONFIGURATION
# ==========================================

BASE_DIR = Path(__file__).resolve().parents[2]

DATABASE_DIR = BASE_DIR / "database"

DATABASE_DIR.mkdir(parents=True, exist_ok=True)

DATABASE_PATH = DATABASE_DIR / "research_history.db"


# ==========================================
# DATABASE CONNECTION
# ==========================================

def get_connection():

    connection = sqlite3.connect(
        DATABASE_PATH,
        check_same_thread=False
    )

    connection.row_factory = sqlite3.Row

    return connection


# ==========================================
# DATABASE INITIALIZATION
# ==========================================

def initialize_database():

    connection = get_connection()

    try:

        cursor = connection.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS research_history (

                id INTEGER PRIMARY KEY AUTOINCREMENT,

                research_type TEXT NOT NULL,

                title TEXT NOT NULL,

                website_url TEXT,

                source_count INTEGER DEFAULT 0,

                total_words INTEGER DEFAULT 0,

                summary TEXT,

                sources TEXT,

                report_path TEXT,

                docx_path TEXT,

                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP

            )
        """)

        # --------------------------------------
        # MIGRATION FOR EXISTING DATABASES
        # --------------------------------------

        cursor.execute("""
            PRAGMA table_info(research_history)
        """)

        columns = [
            row["name"]
            for row in cursor.fetchall()
        ]

        if "docx_path" not in columns:

            cursor.execute("""
                ALTER TABLE research_history
                ADD COLUMN docx_path TEXT
            """)

            print(
                "Database Migration: docx_path column added."
            )

        connection.commit()

        print(
            "Research History Database Initialized Successfully!"
        )

    finally:

        connection.close()


# ==========================================
# SAVE RESEARCH
# ==========================================

def save_research(
    research_type,
    title,
    website_url=None,
    source_count=0,
    total_words=0,
    summary=None,
    sources=None,
    report_path=None,
    docx_path=None
):

    connection = get_connection()

    try:

        cursor = connection.cursor()

        cursor.execute("""
            INSERT INTO research_history (

                research_type,
                title,
                website_url,
                source_count,
                total_words,
                summary,
                sources,
                report_path,
                docx_path

            )

            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)

        """, (

            research_type,
            title,
            website_url,
            source_count,
            total_words,
            summary,
            sources,
            report_path,
            docx_path

        ))

        research_id = cursor.lastrowid

        connection.commit()

        return research_id

    finally:

        connection.close()


# ==========================================
# GET ALL RESEARCH HISTORY
# ==========================================

def get_all_research():

    connection = get_connection()

    try:

        cursor = connection.cursor()

        cursor.execute("""
            SELECT *
            FROM research_history
            ORDER BY created_at DESC
        """)

        records = cursor.fetchall()

        return [
            dict(row)
            for row in records
        ]

    finally:

        connection.close()


# ==========================================
# GET RESEARCH BY ID
# ==========================================

def get_research_by_id(research_id):

    connection = get_connection()

    try:

        cursor = connection.cursor()

        cursor.execute("""
            SELECT *
            FROM research_history
            WHERE id = ?
        """, (research_id,))

        record = cursor.fetchone()

        return (
            dict(record)
            if record
            else None
        )

    finally:

        connection.close()


# ==========================================
# DELETE RESEARCH
# ==========================================

def delete_research(research_id):

    connection = get_connection()

    try:

        cursor = connection.cursor()

        cursor.execute("""
            DELETE FROM research_history
            WHERE id = ?
        """, (research_id,))

        connection.commit()

        return cursor.rowcount > 0

    finally:

        connection.close()