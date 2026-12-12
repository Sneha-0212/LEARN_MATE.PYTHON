"""
database.py - Database Management for LearnMate
------------------------------------------------
This file handles all SQLite database operations:
- Creating tables for subjects, study tasks, assignments, and notes
- Adding, fetching, updating, and deleting records (CRUD)
- Pre-seeding default subjects for first-time use
- Computing aggregate statistics for the progress dashboard
"""

import sqlite3
import os
from datetime import datetime, date

DB_NAME = "learnmate.db"


def get_connection():
    """
    Creates and returns a connection to the SQLite database.
    row_factory is set to sqlite3.Row to allow column access by name.
    """
    conn = sqlite3.connect(DB_NAME, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    """
    Initializes database tables if they do not already exist.
    Also inserts default subjects if the database is newly created.
    """
    conn = get_connection()
    cursor = conn.cursor()

    # 1. Subjects Table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS subjects (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT UNIQUE NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    # 2. Study Tasks Table (for Study Planner)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS study_tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            subject TEXT NOT NULL,
            schedule_date TEXT NOT NULL,
            schedule_time TEXT NOT NULL,
            is_completed INTEGER DEFAULT 0,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    # 3. Assignments Table (for Assignment Tracker)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS assignments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            subject TEXT NOT NULL,
            deadline_date TEXT NOT NULL,
            deadline_time TEXT NOT NULL,
            status TEXT DEFAULT 'Pending',
            notes TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    # 4. Notes Table (for Smart Notes)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS notes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            subject TEXT NOT NULL,
            content TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    # Pre-seed default subjects if none exist
    cursor.execute("SELECT COUNT(*) as cnt FROM subjects")
    count = cursor.fetchone()["cnt"]
    if count == 0:
        default_subjects = [
            "Artificial Intelligence",
            "Python Programming",
            "Data Structures & Algorithms",
            "Discrete Mathematics",
            "Database Management Systems"
        ]
        cursor.executemany(
            "INSERT OR IGNORE INTO subjects (name) VALUES (?)",
            [(s,) for s in default_subjects]
        )

        # Pre-seed sample study tasks for a rich first-run experience
        sample_tasks = [
            ("Review Lecture on Neural Networks", "Artificial Intelligence", str(date.today()), "10:00", 1),
            ("Solve Binary Search Tree Problems", "Data Structures & Algorithms", str(date.today()), "14:30", 0),
            ("Practice SQL Queries & Joins", "Database Management Systems", str(date.today()), "17:00", 1),
            ("Complete Matplotlib Plotting Lab", "Python Programming", str(date.today()), "19:00", 0)
        ]
        cursor.executemany(
            """
            INSERT INTO study_tasks (title, subject, schedule_date, schedule_time, is_completed)
            VALUES (?, ?, ?, ?, ?)
            """,
            sample_tasks
        )

        # Pre-seed sample assignments
        sample_assignments = [
            ("AI Search Algorithms Mini-Project", "Artificial Intelligence", str(date.today()), "23:59", "Completed", "Implemented Breadth-First and Depth-First Search in Python."),
            ("Data Structures Lab Assignment 3", "Data Structures & Algorithms", str(date.today()), "23:59", "In Progress", "Implement circular queue and doubly linked list."),
            ("Python Streamlit Web App", "Python Programming", str(date.today()), "23:59", "Pending", "Develop LearnMate study assistant website.")
        ]
        cursor.executemany(
            """
            INSERT INTO assignments (title, subject, deadline_date, deadline_time, status, notes)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            sample_assignments
        )

        # Pre-seed sample smart note
        sample_note_title = "Fundamentals of Artificial Intelligence"
        sample_note_content = (
            "Artificial intelligence is a branch of computer science that develops smart machines capable of performing tasks that typically require human intelligence.\n\n"
            "Machine learning is a core subset of artificial intelligence that allows algorithms to learn from historical training data without being explicitly programmed.\n\n"
            "Supervised learning algorithms learn from labeled datasets to predict continuous or categorical outcomes.\n\n"
            "Unsupervised learning discovers hidden patterns and natural clusters in unlabeled datasets.\n\n"
            "Deep learning utilizes multi-layer artificial neural networks inspired by the human brain to solve complex vision and speech recognition problems.\n\n"
            "Natural language processing enables computers to comprehend, interpret, and generate human language effectively."
        )
        cursor.execute(
            "INSERT INTO notes (title, subject, content) VALUES (?, ?, ?)",
            (sample_note_title, "Artificial Intelligence", sample_note_content)
        )

    conn.commit()
    conn.close()


# -------------------------------------------------------------
# SUBJECTS CRUD FUNCTIONS
# -------------------------------------------------------------

def get_subjects():
    """Returns a list of all subject names."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT name FROM subjects ORDER BY name ASC")
    rows = cursor.fetchall()
    conn.close()
    return [row["name"] for row in rows]


def add_subject(name):
    """Adds a new subject. Returns (True, message) or (False, error)."""
    name = name.strip()
    if not name:
        return False, "Subject name cannot be empty."
    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("INSERT INTO subjects (name) VALUES (?)", (name,))
        conn.commit()
        return True, f"Subject '{name}' added successfully."
    except sqlite3.IntegrityError:
        return False, f"Subject '{name}' already exists."
    finally:
        conn.close()


def delete_subject(name):
    """Deletes a subject from the subjects table."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM subjects WHERE name = ?", (name,))
    conn.commit()
    conn.close()
    return True


# -------------------------------------------------------------
# STUDY TASKS CRUD FUNCTIONS
# -------------------------------------------------------------

def add_study_task(title, subject, schedule_date, schedule_time):
    """Adds a new study schedule task."""
    title = title.strip()
    if not title:
        return False, "Task title cannot be empty."
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        """
        INSERT INTO study_tasks (title, subject, schedule_date, schedule_time, is_completed)
        VALUES (?, ?, ?, ?, 0)
        """,
        (title, subject, str(schedule_date), str(schedule_time))
    )
    conn.commit()
    conn.close()
    return True, "Study task scheduled successfully."


def get_study_tasks(filter_status=None):
    """
    Fetches tasks with an optional filter:
    - None or 'All': all tasks
    - 'Pending': is_completed == 0
    - 'Completed': is_completed == 1
    """
    conn = get_connection()
    cursor = conn.cursor()
    query = "SELECT * FROM study_tasks"
    params = []

    if filter_status == "Pending":
        query += " WHERE is_completed = 0"
    elif filter_status == "Completed":
        query += " WHERE is_completed = 1"

    query += " ORDER BY schedule_date ASC, schedule_time ASC"
    cursor.execute(query, params)
    rows = cursor.fetchall()
    conn.close()
    return [dict(row) for row in rows]


def toggle_task_status(task_id, current_status):
    """Toggles task status between 0 (Pending) and 1 (Completed)."""
    new_status = 0 if current_status == 1 else 1
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("UPDATE study_tasks SET is_completed = ? WHERE id = ?", (new_status, task_id))
    conn.commit()
    conn.close()


def delete_study_task(task_id):
    """Deletes a study task by ID."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM study_tasks WHERE id = ?", (task_id,))
    conn.commit()
    conn.close()


# -------------------------------------------------------------
# ASSIGNMENTS CRUD FUNCTIONS
# -------------------------------------------------------------

def add_assignment(title, subject, deadline_date, deadline_time, status="Pending", notes=""):
    """Adds a new assignment."""
    title = title.strip()
    if not title:
        return False, "Assignment title cannot be empty."
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        """
        INSERT INTO assignments (title, subject, deadline_date, deadline_time, status, notes)
        VALUES (?, ?, ?, ?, ?, ?)
        """,
        (title, subject, str(deadline_date), str(deadline_time), status, notes)
    )
    conn.commit()
    conn.close()
    return True, "Assignment added successfully."


def get_assignments(filter_status=None):
    """Fetches assignments with optional status filter."""
    conn = get_connection()
    cursor = conn.cursor()
    query = "SELECT * FROM assignments"
    params = []

    if filter_status and filter_status != "All":
        query += " WHERE status = ?"
        params.append(filter_status)

    query += " ORDER BY deadline_date ASC, deadline_time ASC"
    cursor.execute(query, params)
    rows = cursor.fetchall()
    conn.close()
    return [dict(row) for row in rows]


def update_assignment_status(assignment_id, new_status):
    """Updates the status of an assignment ('Pending', 'In Progress', 'Completed')."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("UPDATE assignments SET status = ? WHERE id = ?", (new_status, assignment_id))
    conn.commit()
    conn.close()


def delete_assignment(assignment_id):
    """Deletes an assignment by ID."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM assignments WHERE id = ?", (assignment_id,))
    conn.commit()
    conn.close()


# -------------------------------------------------------------
# SMART NOTES CRUD FUNCTIONS
# -------------------------------------------------------------

def add_note(title, subject, content):
    """Saves a new study note."""
    title = title.strip()
    content = content.strip()
    if not title:
        return False, "Note title cannot be empty."
    if not content:
        return False, "Note content cannot be empty."

    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO notes (title, subject, content) VALUES (?, ?, ?)",
        (title, subject, content)
    )
    conn.commit()
    conn.close()
    return True, "Study note saved successfully."


def get_notes(subject_filter=None):
    """Fetches all notes, optionally filtered by subject."""
    conn = get_connection()
    cursor = conn.cursor()
    if subject_filter and subject_filter != "All":
        cursor.execute("SELECT * FROM notes WHERE subject = ? ORDER BY id DESC", (subject_filter,))
    else:
        cursor.execute("SELECT * FROM notes ORDER BY id DESC")
    rows = cursor.fetchall()
    conn.close()
    return [dict(row) for row in rows]


def delete_note(note_id):
    """Deletes a note by ID."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM notes WHERE id = ?", (note_id,))
    conn.commit()
    conn.close()


# -------------------------------------------------------------
# DASHBOARD AGGREGATE STATISTICS
# -------------------------------------------------------------

def get_dashboard_stats():
    """Computes summary statistics for the progress dashboard."""
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) as total FROM subjects")
    total_subjects = cursor.fetchone()["total"]

    cursor.execute("SELECT COUNT(*) as total FROM study_tasks")
    total_tasks = cursor.fetchone()["total"]

    cursor.execute("SELECT COUNT(*) as completed FROM study_tasks WHERE is_completed = 1")
    completed_tasks = cursor.fetchone()["completed"]
    pending_tasks = total_tasks - completed_tasks

    cursor.execute("SELECT COUNT(*) as total FROM assignments")
    total_assignments = cursor.fetchone()["total"]

    cursor.execute("SELECT COUNT(*) as completed FROM assignments WHERE status = 'Completed'")
    completed_assignments = cursor.fetchone()["completed"]
    pending_assignments = total_assignments - completed_assignments

    cursor.execute("SELECT COUNT(*) as total FROM notes")
    total_notes = cursor.fetchone()["total"]

    # Subject-wise study task distribution
    cursor.execute("""
        SELECT subject, COUNT(*) as task_count
        FROM study_tasks
        GROUP BY subject
    """)
    subject_tasks = [dict(row) for row in cursor.fetchall()]

    # Tasks by completion status
    conn.close()

    return {
        "total_subjects": total_subjects,
        "total_tasks": total_tasks,
        "completed_tasks": completed_tasks,
        "pending_tasks": pending_tasks,
        "total_assignments": total_assignments,
        "completed_assignments": completed_assignments,
        "pending_assignments": pending_assignments,
        "total_notes": total_notes,
        "subject_tasks": subject_tasks
    }
