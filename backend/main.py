from fastapi import FastAPI
import psycopg2

app = FastAPI()         # Creating an object

connection = psycopg2.connect(
    host = 'localhost',
    port = '5433',
    database = 'postgres',
    user = 'postgres',
    password = '8401177662'
)

# Get all students
@app.get('/students')
def get_all_students():
    cursor = connection.cursor()        # It execute the query
    cursor.execute('SELECT * FROM students')
    rows = cursor.fetchall()
    
    result = []
    for row in rows:
        result.append({
            'id' : row[0],
            'name' : row[1],
            'course' : row[2]
        })
    cursor.close()    
    return result

# Get Single Student
@app.get('/students/{id}')
def get_single_student(id: int):
    cursor = connection.cursor()
    cursor.execute('SELECT * FROM students WHERE id=%s', (id,))
    row = cursor.fetchone()

    cursor.close()
    return {
        'id' : row[0],
        'name' : row[1],
        'course' : row[2]
    }