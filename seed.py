import faker
import random
from random import randint, choice
import sqlite3


NUMBER_USERS = 3
STATUS = ['new', 'in progress', 'completed']
NUMBER_TASKS = 5

def generate_fake_data(number_users, status, number_tasks) -> tuple():
    fake_users = []
    fake_tasks = []

    fake_data = faker.Faker()

    for _ in range (number_users):
        fake_users.append({
            "fullname": fake_data.name(),
            "email": fake_data.email()
            })
    
    for _ in range (number_tasks):
        fake_tasks.append({
           "title": fake_data.text(max_nb_chars=100),
           "description": fake_data.paragraph(),
           "status_id": random.randint(1, len(status)),
           "user_id": random.randint(1, number_users)
        })
       
    return fake_users, status, fake_tasks


def prepare_data (fake_users, status, fake_tasks) -> tuple():
    prep_users = []
    prep_status = []
    prep_tasks = []

    for user in fake_users:
        ind_user = (user["fullname"], user["email"])
        prep_users.append(ind_user)
    
        
    for status_name in status:
        prep_status.append((status_name,))
    
    for task in fake_tasks:
        ind_task = (task["title"],task["description"], task["status_id"], task["user_id"] )
        prep_tasks.append(ind_task)
    
    return prep_users, prep_tasks, prep_status

def insert_data_to_db (users, status, tasks) -> None:
    with sqlite3.connect('task_manager.db') as con:
        cur = con.cursor()

        sql_to_users = """INSERT OR IGNORE INTO users(fullname, email)
        VALUES (?, ?)"""
        cur.executemany(sql_to_users, users)

        sql_to_status = """INSERT OR IGNORE INTO status(name)
        VALUES (?)"""
        cur.executemany(sql_to_status, status)

        sql_to_tasks = """INSERT INTO tasks(title, description, status_id, user_id)
        VALUES (?, ?, ?, ?)"""
        cur.executemany(sql_to_tasks, tasks)

        con.commit()

if __name__ == "__main__":
    users, status, tasks = prepare_data(*generate_fake_data(NUMBER_USERS, STATUS, NUMBER_TASKS))
    insert_data_to_db(users, status, tasks)    

