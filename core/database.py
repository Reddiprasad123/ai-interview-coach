import mysql.connector
import os
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()


def get_connection():
    return mysql.connector.connect(
        host=os.getenv("MYSQL_HOST"),
        port=int(os.getenv("MYSQL_PORT")),
        user=os.getenv("MYSQL_USER"),
        password=os.getenv("MYSQL_PASSWORD"),
        database=os.getenv("MYSQL_DATABASE")
    )


def save_question_to_db(session_id, job_role, subcategory, question, user_answer, score, feedback, model_answer):
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO interview_sessions
            (session_id, job_role, subcategory, question, user_answer, score, feedback, model_answer, created_at)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
        """, (
            session_id,
            job_role,
            subcategory,
            question,
            user_answer,
            score,
            feedback,
            model_answer,
            datetime.now()
        ))
        conn.commit()
        cursor.close()
        conn.close()
        print("✅ Question saved to MySQL!")
    except Exception as e:
        print(f"❌ MySQL Error: {e}")


def save_session_summary(session_id, job_role, subcategory, scores):
    try:
        avg_score = round(sum(scores) / len(scores), 1) if scores else 0
        excellent = sum(1 for s in scores if s >= 8)
        poor = sum(1 for s in scores if s < 5)

        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO session_summary
            (session_id, job_role, subcategory, avg_score, total_questions, excellent_count, poor_count, created_at)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
        """, (
            session_id,
            job_role,
            subcategory,
            avg_score,
            len(scores),
            excellent,
            poor,
            datetime.now()
        ))
        conn.commit()
        cursor.close()
        conn.close()
        print("✅ Session summary saved!")
    except Exception as e:
        print(f"❌ MySQL Error saving summary: {e}")


def get_all_sessions():
    try:
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("""
            SELECT session_id, job_role, subcategory, avg_score,
                   total_questions, excellent_count, poor_count, created_at
            FROM session_summary
            ORDER BY created_at DESC
        """)
        rows = cursor.fetchall()
        cursor.close()
        conn.close()
        return rows
    except Exception as e:
        print(f"❌ MySQL Error fetching sessions: {e}")
        return []


def get_session_questions(session_id):
    try:
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("""
            SELECT question, user_answer, score, feedback, model_answer
            FROM interview_sessions
            WHERE session_id = %s
            ORDER BY created_at ASC
        """, (session_id,))
        rows = cursor.fetchall()
        cursor.close()
        conn.close()
        return rows
    except Exception as e:
        print(f"❌ MySQL Error: {e}")
        return []