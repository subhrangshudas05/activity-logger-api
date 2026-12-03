import sqlite3

DB_NAME = 'log.db'

def get_connection():

    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row

    return conn

def init_db():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS logs(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            topic TEXT NOT NULL,
            minutes INTEGER NOT NULL CHECK(minutes>0),
            category TEXT DEFAULT 'general',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conn.commit()
    conn.close()

def insert_log( topic:str, minutes:int, category: str = 'general' ) ->int :

    conn= get_connection()
    cursor=conn.cursor()

    cursor.execute(
        "INSERT INTO logs (topic, minutes, category) VALUES ( ?, ?, ? )",
        (topic, minutes, category)
    )

    new_id = cursor.lastrowid
    conn.commit()
    conn.close()
    return new_id

def fetch_logs(category: str | None = None) ->list[dict]:

    conn= get_connection()
    cursor = conn.cursor()

    if category:
        cursor.execute(
            "SELECT id, topic, minutes, category, created_at FROM logs WHERE category = ? ORDER BY created_at DESC",
            (category,),
        )
    else:
        cursor.execute(
            "SELECT id, topic, minutes, category, created_at FROM logs ORDER BY created_at DESC"
         )

    rows= cursor.fetchall()
    conn.close()
    return[dict(row) for row in rows]

def update_log( 
        id: int, 
        topic: str| None = None, 
        minutes: int |None = None , 
        category: str | None = None
    ) -> bool :
        
        fields=[]
        values=[]

        if topic is not None:
             fields.append("topic = ?")
             values.append(topic)
        if minutes is not None:
             fields.append("minutes = ?")
             values.append(minutes)
        if category is not None:
             fields.append("category = ?")
             values.append(category)

        if not fields:
             return False

        values.append(id)
        query=f"UPDATE logs SET {', '.join(fields)} WHERE id = ?"

        conn=get_connection()
        try:
             with conn:
                  cursor = conn.cursor()
                  cursor.execute(query, tuple(values))
                  return cursor.rowcount > 0
        finally:
             conn.close()

def delete_log( id:int ) -> bool:

    conn=get_connection()
    try:
         with conn:
              cursor=conn.cursor()
              cursor.execute("DELETE FROM logs WHERE id=?",(id,))
              return cursor.rowcount > 0
    finally:
          conn.close()
          
            


if __name__ == '__main__':
    init_db()
    row_id= insert_log("Python SQLite setup" , 40, 'backend')
    print(f"inserted row id is :{row_id}")
    print("All logs:",fetch_logs())