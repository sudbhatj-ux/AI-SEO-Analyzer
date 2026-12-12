import sqlite3
import json
from pathlib import Path
from datetime import datetime
DB_PATH = Path(__file__).parent /"seo_analyzer.db"

def get_connection():
    connection = sqlite3.connect(DB_PATH)
    connection.execute("PRAGMA foreign_keys =  ON")
    return connection

def create_tables():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS website_analysis (
        analysis_id INTEGER PRIMARY KEY AUTOINCREMENT,
        website_url TEXT NOT NULL,
        analysis_date TEXT NOT NULL,
        seo_results TEXT NOT NULL
        )
    """)
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS keyword_analysis(
        keyword_id INTEGER PRIMARY KEY AUTOINCREMENT,
        analysis_id INTEGER NOT NULL,
        keyword_results TEXT NOT NULL,
        FOREIGN KEY(analysis_id)
            REFERENCES website_analysis(analysis_id)
            ON DELETE CASCADE
        )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS ai_recommendations(
        recommendation_id INTEGER PRIMARY KEY AUTOINCREMENT,
        analysis_id INTEGER NOT NULL,
        recommendations TEXT NOT NULL,
        FOREIGN KEY(analysis_id)
            REFERENCES website_analysis(analysis_id)
            ON DELETE CASCADE
        )
    """)
    connection.commit()
    connection.close()
def save_analysis(url,seo_results,keyword_results,recommendations):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
    INSERT INTO website_analysis
    (website_url,analysis_date,seo_results)
    VALUES(?,?,?)
    """,(
        url,
        datetime.now().isoformat(timespec="seconds"),
        json.dumps(seo_results)

    ))
    analysis_id = cursor.lastrowid
    cursor.execute("""
    INSERT INTO keyword_analysis
    (analysis_id,keyword_results)
    VALUES(?,?)
    """,(
        analysis_id,
        json.dumps(keyword_results,default=lambda value: value.item())
    ))

    cursor.execute("""
    INSERT INTO ai_recommendations
    (analysis_id,recommendations)
    VALUES(?,?)
    """,(
        analysis_id,
        recommendations
        ))
    connection.commit()
    connection.close()
    return analysis_id


def get_analysis_history():
    connection = get_connection()
    cursor = connection.cursor()


    cursor.execute("""
    SELECT analysis_id,website_url,analysis_date
    FROM website_analysis
    ORDER BY analysis_id DESC
    """)
    history = cursor.fetchall()
    connection.close()
    return history  

def get_analysis_details(analysis_id):
    connection= get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT seo_results
        FROM website_analysis
        WHERE analysis_id = ?
    """,(analysis_id,))

    seo_data = cursor.fetchone()

    cursor.execute("""
        SELECT keyword_results
        FROM keyword_analysis
        WHERE analysis_id = ?
    """,(analysis_id,))
    keyword_data = cursor.fetchone()

    cursor.execute("""
        SELECT recommendations
        FROM ai_recommendations
        WHERE analysis_id =? 
    """,(analysis_id,))

    recommendation_data = cursor.fetchone()
    connection.close()

    if not seo_data or not keyword_data or not recommendation_data:
        return None
    return {
       "seo_results":json.loads(seo_data[0]),
       "keyword_results": json.loads(keyword_data[0]),
       "recommendations": recommendation_data[0]
    }


