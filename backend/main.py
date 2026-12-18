from fastapi import FastAPI, HTTPException 
import psycopg2
from pydantic import BaseModel

app = FastAPI()                                     # Creating an object

connection = psycopg2.connect(
    host = 'localhost',
    port = '5433',
    database = 'postgres',
    user = 'postgres',
    password = '8401177662'
)

class Students(BaseModel):              # Class Validation
    id: int = None
    name: str = None
    course: str = None

# Get all students
@app.get('/students')
def get_all_students():
    cursor = connection.cursor()                    # It execute the query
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
    try:
        cursor = connection.cursor()
        cursor.execute('SELECT * FROM students WHERE id=%s', (id,))
        row = cursor.fetchone()

        cursor.close()
        return {
            'id' : row[0],
            'name' : row[1],
            'course' : row[2]
        }
    except:
        raise HTTPException(status_code=404, detail='ID Not Found')

# Create Student Record 
@app.post('/students')
def create_students_record(student: Students):
    try:
        cursor = connection.cursor()
        cursor.execute(
            'INSERT INTO students VALUES (%s, %s, %s)',(student.id,student.name,student.course)
            )
        connection.commit()
        cursor.close()
        raise HTTPException(status_code=201, detail='Student record Successfully Created')
    
    except psycopg2.IntegrityError:
        connection.rollback()                   
        raise HTTPException(status_code=400, detail='Student Id Already Existed')

# Updating/Replacing Records 
@app.put('/students/{id}')
def update_student_record(id: int, student: Students):
    try:
        cursor = connection.cursor()
        cursor.execute(
            'UPDATE students SET id=%s, name=%s, course=%s WHERE id=%s', 
            (student.id, student.name, student.course, id)
            )
        if(cursor.rowcount==0):
            cursor.close()
            raise HTTPException(status_code=404, detail='Invalid ID')
        connection.commit()
        cursor.close()
        raise HTTPException(status_code=201, detail='Record Update Successfully')
    
    except psycopg2.IntegrityError:
        raise HTTPException(status_code=400, detail='The New Id Already Existed')

# Partial Update

@app.patch('/students/{id}')
def partial_update(id: int, student: Students):
    cursor = connection.cursor()
    if student.id != None:
        cursor.execute('UPDATE students SET  id=%s WHERE id=%s', (student.id, id))
    if student.name != None:
        cursor.execute('UPDATE students SET  name=%s WHERE id=%s', (student.name, id))
    if student.course != None:
        cursor.execute('UPDATE students SET course=%s WHERE id=%s', (student.course, id))
    if(cursor.rowcount==0):
        cursor.close()
        raise HTTPException(status_code=404, detail='Invalid ID')
    connection.commit()
    raise HTTPException(status_code=201, detail='Record Updated')

# Delete records
@app.delete('/students/{id}')
def delete_student_record(id: int):
    cursor = connection.cursor()
    cursor.execute('DELETE FROM students WHERE id=%s', (id,))
    connection.commit()
    if(cursor.rowcount==0):
        cursor.close()
        raise HTTPException(status_code=404, detail='Invalid ID')
    cursor.close()
    raise HTTPException(status_code=201, detail='Record Deleted')