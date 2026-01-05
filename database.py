"""
Database module for AI Teaching Assistant
Handles all SQLite database operations for documents, scripts, and avatars
"""
import sqlite3
from datetime import datetime
from config import DATABASE_PATH


def init_db():
    """Initialize the database with required tables"""
    conn = sqlite3.connect(DATABASE_PATH)
    c = conn.cursor()
    
    # Documents table
    c.execute('''CREATE TABLE IF NOT EXISTS documents
                 (id INTEGER PRIMARY KEY AUTOINCREMENT,
                  name TEXT,
                  content TEXT,
                  upload_date TEXT,
                  file_size INTEGER)''')
    
    # Scripts table
    c.execute('''CREATE TABLE IF NOT EXISTS scripts
                 (id INTEGER PRIMARY KEY AUTOINCREMENT,
                  content TEXT,
                  topic TEXT,
                  created_date TEXT)''')
    
    # Avatars table
    c.execute('''CREATE TABLE IF NOT EXISTS avatars
                 (id INTEGER PRIMARY KEY AUTOINCREMENT,
                  image_data BLOB,
                  upload_date TEXT)''')
    
    conn.commit()
    conn.close()


# Document Operations
def add_document(name, content, file_size):
    """Add a new document to the database"""
    conn = sqlite3.connect(DATABASE_PATH)
    c = conn.cursor()
    c.execute("INSERT INTO documents (name, content, upload_date, file_size) VALUES (?, ?, ?, ?)",
              (name, content, datetime.now().isoformat(), file_size))
    conn.commit()
    doc_id = c.lastrowid
    conn.close()
    return doc_id


def get_all_documents():
    """Retrieve all documents from the database"""
    conn = sqlite3.connect(DATABASE_PATH)
    c = conn.cursor()
    c.execute("SELECT * FROM documents ORDER BY upload_date DESC")
    docs = c.fetchall()
    conn.close()
    return docs


def delete_document(doc_id):
    """Delete a document by ID"""
    conn = sqlite3.connect(DATABASE_PATH)
    c = conn.cursor()
    c.execute("DELETE FROM documents WHERE id=?", (doc_id,))
    conn.commit()
    conn.close()


# Script Operations
def save_script(content, topic):
    """Save a generated script to the database"""
    conn = sqlite3.connect(DATABASE_PATH)
    c = conn.cursor()
    c.execute("INSERT INTO scripts (content, topic, created_date) VALUES (?, ?, ?)",
              (content, topic, datetime.now().isoformat()))
    conn.commit()
    conn.close()


# Avatar Operations
def save_avatar(image_data):
    """Save an avatar image to the database"""
    conn = sqlite3.connect(DATABASE_PATH)
    c = conn.cursor()
    c.execute("INSERT INTO avatars (image_data, upload_date) VALUES (?, ?)",
              (image_data, datetime.now().isoformat()))
    conn.commit()
    conn.close()


def get_latest_avatar():
    """Retrieve the most recently uploaded avatar"""
    conn = sqlite3.connect(DATABASE_PATH)
    c = conn.cursor()
    c.execute("SELECT image_data FROM avatars ORDER BY upload_date DESC LIMIT 1")
    result = c.fetchone()
    conn.close()
    return result[0] if result else None


# Utility Operations
def clear_all_data():
    """Clear all data from the database (documents, scripts, avatars)"""
    conn = sqlite3.connect(DATABASE_PATH)
    c = conn.cursor()
    c.execute("DELETE FROM documents")
    c.execute("DELETE FROM scripts")
    c.execute("DELETE FROM avatars")
    conn.commit()
    conn.close()
