import sqlite3
from sqlite3 import Error
from create_database import create_database, task_manager


def get_tasks_by_user(con, user_id):
    """
    Отримати всі завдання певного користувача за його user_id.
    """
    all_tasks_by_user = None
    cur = con.cursor()
    try:
        cur.execute("SELECT * FROM tasks WHERE user_id=?", (user_id,))
        all_tasks_by_user = cur.fetchall()
    except Error as e:
        print(e)
    finally:
        cur.close()
    return all_tasks_by_user


def get_tasks_by_status(con, status_name):
    """
    Вибрати завдання за певним статусом.
    """
    all_tasks_by_status = None
    cur = con.cursor()
    try:
        cur.execute("""
            SELECT * 
            FROM tasks 
            JOIN status on tasks.status_id = status.id
            WHERE status.name=?
        """, (status_name,))
        all_tasks_by_status = cur.fetchall()
    except Error as e:
        print(e)
    finally:
        cur.close()
    return all_tasks_by_status


def update_task_status(con, task_id, new_status_name):
    """
    Отримати id статусу по назві, а потім оновити статус конкретного завдання.
    """
    cur = con.cursor()
    try:
        cur.execute("SELECT id FROM status WHERE name=?", (new_status_name,))
        new_status = cur.fetchone()

        if not new_status:
            print(f"Статус '{new_status_name}' не знайдено у таблиці status")
            return

        status_id = new_status[0]
        cur.execute("UPDATE tasks SET status_id=? WHERE id=?", (status_id, task_id))
        con.commit()
    except Error as e:
        print(e)
    finally:
        cur.close()


def get_user_no_tasks(con):
    """
    Отримати список користувачів, які не мають жодного завдання.
    """
    user_no_tasks = None
    cur = con.cursor()
    try:
        cur.execute("SELECT * FROM users WHERE id NOT IN (SELECT user_id FROM tasks)")
        user_no_tasks = cur.fetchall()
    except Error as e:
        print(e)
    finally:
        cur.close()
    return user_no_tasks


def add_task(con, task_title, task_description, task_status_id, task_user_id):
    """
    Додати нове завдання.
    """
    cur = con.cursor()
    try:
        cur.execute("""
            INSERT INTO tasks(title, description, status_id, user_id)
            VALUES (?, ?, ?, ?)
        """, (task_title, task_description, task_status_id, task_user_id))
        con.commit()
    except Error as e:
        print(e)
    finally:
        cur.close()


def get_unfinished_tasks(con):
    """
    Отримати всі завдання, які ще не завершено.
    """
    unfinished_tasks = None
    cur = con.cursor()
    try:
        cur.execute("""
            SELECT * 
            FROM tasks 
            JOIN status on tasks.status_id = status.id
            WHERE status.name != 'completed'
        """)
        unfinished_tasks = cur.fetchall()
    except Error as e:
        print(e)
    finally:
        cur.close()
    return unfinished_tasks


def delete_task(con, id):
    """
    Видалити конкретне завдання за його id.
    """
    cur = con.cursor()
    try:
        cur.execute("DELETE FROM tasks WHERE id=?", (id,))
        con.commit()
    except Error as e:
        print(e)
    finally:
        cur.close()


def get_users_by_email(con, email):
    """
    Знайти користувачів з певною електронною поштою.
    """
    users_by_email = None
    cur = con.cursor()
    try:
        cur.execute("""
            SELECT *
            FROM users
            WHERE email LIKE ?
            ORDER BY fullname
        """, (email,))
        users_by_email = cur.fetchall()
    except Error as e:
        print(e)
    finally:
        cur.close()
    return users_by_email


def update_user_name(con, new_name, id):
    """
    Оновити ім'я користувача.
    """
    cur = con.cursor()
    try:
        cur.execute("UPDATE users SET fullname = ? WHERE id = ?", (new_name, id))
        con.commit()
    except Error as e:
        print(e)
    finally:
        cur.close()


def get_num_tasks_by_status(con):
    """
    Отримати кількість завдань для кожного статусу.
    """
    num_tasks_by_status = None
    cur = con.cursor()
    try:
        cur.execute("""
            SELECT COUNT(status_id) AS total_tasks, status_id
            FROM tasks
            GROUP BY status_id
        """)
        num_tasks_by_status = cur.fetchall()
    except Error as e:
        print(e)
    finally:
        cur.close()
    return num_tasks_by_status


def get_tasks_by_email(con, domain):
    """
    Отримати завдання користувачів з певною доменною частиною email.
    """
    tasks_by_email = None
    cur = con.cursor()
    try:
        domain_like = f"%@{domain}"
        cur.execute("""
            SELECT *
            FROM users
            JOIN tasks ON users.id = tasks.user_id
            WHERE email LIKE ?
            ORDER BY tasks.title
        """, (domain_like,))
        tasks_by_email = cur.fetchall()
    except Error as e:
        print(e)
    finally:
        cur.close()
    return tasks_by_email


def users_and_tasks_by_status(con, status_name='in progress'):
    """
    Вибрати користувачів та їхні завдання, які є у статусі 'in progress'.
    """
    cur = con.cursor()
    users_and_tasks = None
    try:
        cur.execute("SELECT id FROM status WHERE name=?", (status_name,))
        status_check = cur.fetchone()
        if not status_check:
            print(f"Статус '{status_name}' не знайдено у таблиці status")
            return
        target_status_id = status_check[0]

        cur.execute("""
            SELECT tasks.user_id, tasks.id
            FROM tasks
            INNER JOIN users ON users.id = tasks.user_id
            WHERE tasks.status_id = ?
        """, (target_status_id,))
        users_and_tasks = cur.fetchall()
    except Error as e:
        print(e)
    finally:
        cur.close()
    return users_and_tasks


def get_users_and_num_tasks(con):
    """
    Отримати користувачів та кількість їхніх завдань.
    """
    cur = con.cursor()
    users_and_num_tasks = None
    try:
        cur.execute("""
            SELECT users.id, users.fullname, COUNT(tasks.id) AS total_tasks
            FROM users
            LEFT JOIN tasks ON users.id = tasks.user_id
            GROUP BY users.id
            ORDER BY users.fullname
        """)
        users_and_num_tasks = cur.fetchall()
    except Error as e:
        print(e)
    finally:
        cur.close()
    return users_and_num_tasks
