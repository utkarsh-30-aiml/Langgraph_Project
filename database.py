import psycopg2


conn = psycopg2.connect(
    host="localhost",
    database="chatbot",
    user="postgres",
    password="12345678"
)

cursor = conn.cursor()


def create_chat(thread_id, title):

    cursor.execute(
        """
        INSERT INTO chats
        (thread_id,title)
        VALUES (%s,%s)
        """,
        (thread_id, title)
    )

    conn.commit()


def get_chats():

    cursor.execute(
        """
        SELECT thread_id,title
        FROM chats
        ORDER BY created_at DESC
        """
    )

    return cursor.fetchall()


def save_message(
        thread_id,
        role,
        content):

    cursor.execute(
        """
        INSERT INTO messages
        (thread_id,role,content)
        VALUES (%s,%s,%s)
        """,
        (thread_id, role, content)
    )

    conn.commit()


def load_messages(thread_id):

    cursor.execute(
        """
        SELECT role,content
        FROM messages
        WHERE thread_id=%s
        ORDER BY id
        """,
        (thread_id,)
    )

    return cursor.fetchall()


def delete_chat(thread_id):

    cursor.execute(
        """
        DELETE FROM messages
        WHERE thread_id=%s
        """,
        (thread_id,)
    )

    cursor.execute(
        """
        DELETE FROM chats
        WHERE thread_id=%s
        """,
        (thread_id,)
    )

def get_next_chat_number():

    cursor.execute(
        """
        SELECT MAX(
            CAST(
                SUBSTRING(title FROM 6)
                AS INTEGER
            )
        )
        FROM chats
        WHERE title LIKE 'Chat_%'
        """
    )

def get_next_chat_number():

    cursor.execute(
        """
        SELECT COUNT(*)
        FROM chats
        """
    )

    count = cursor.fetchone()[0]

    return count + 1

conn.commit()

    