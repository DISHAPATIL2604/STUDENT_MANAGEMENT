from fastapi import FastAPI 
import psycopg2
from pydantic import BaseModel
from dotenv import load_dotenv
import os
from fastapi.middleware.cors import CORSMiddleware

#Uvicorn : is an ASGI server that is used to run FastAPI applications. 
#It is a lightning-fast ASGI server implementation, using uvloop and httptools.
# psycopg2 : Tell python to run libraries as script
#load_dotenv() is used to load the environment variables from the .env file into the Python script.
#pydantic and starllet are the dependencies of FastAPI it will be installed directly when FastAPI is installed 
# it is used to validate the data that is sent to the API and to ensure that it is in the correct format.

load_dotenv() 
app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # allow all origins to access the API
    allow_credentials=False, # allow credentials to be sent with requests (cookies/authentication header)
    allow_methods=["*"], # allow all HTTP methods (GET, POST, PUT, DELETE, etc.) to be used when accessing the API
    allow_headers=["*"], # allow all headers to be sent with requests
)

#Get All Students
# connection = psycopg2.connect(
#     host = os.getenv("HOST"),
#     port = os.getenv("PORT"),
#     database = os.getenv("DATABASE"),
#     user = os.getenv("USER"),
#     password = os.getenv("PASSWORD")
# )

#TO POINT TO NEON DATABASE
connection = psycopg2.connect(os.getenv("DATABASE_URL"))


#cursoe is created on connection 



#class is used to define the structure of the data that will be sent to the API.
#it is used to validate the data that is sent to the API and to ensure that it is in the correct format.
#it inherits from the BaseModel class, which is provided by the Pydantic library.

class Student(BaseModel):
    id : int = None #id is converted into int and its default value is None
    name : str = None
    course : str = None

# IP methods used 
# GET() 
# POST()
# PUT()
# PATCH
# DELETE()

@app.get("/students")
def get_students():
    cursor = connection.cursor()
    cursor.execute('SELECT * FROM Students')
    rows = cursor.fetchall()
    cursor.close()
    result = []
    for row in rows:
        #where row is tuple and rows is list
        result.append({
            "id" : row[0],
            "name" : row[1],
            "course" : row[2]
        })
    return result

# Get data od single student
@app.get("/students/{id}")
def get_single_student(id:int): # datatype hinting
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM Students WHERE id=%s" , (id,))
    row = cursor.fetchone()
    cursor.close()
    return {
        "id" : row[0],
        "name" : row[1],
        "course" : row[2]
    }

# ---------------------------------------------------------------------------------------------------------------------------------------------
# @app.get("/")
# def home():
#     return{
#         "message": 'Welcome to FastAPI'
#     }
# # new process id will be alocated to this new port

# @app.get("/users") # @ is the decorator syntax in Python, which is used to modify the behavior of functions or classes. 
# #In this case, it is used to define a route for the FastAPI application.
# # .get is the http method that is used to retrieve data from the server.
# def get_users(): #function that is called when the /users route is accessed with a GET request.
#     return {
#         "message" : "This is User Data"
#     }
# # the server runs compile time so it has to stop the server manually and restart the server
# # using --reload it will reload the the server automatically when there are any changes in code
# # http://127.0.0.1:8000/users this is scoket(localhost+port) + API endpoint (/users)
# # home_route = route of homepage is /
# atleast one line should be there in the block
# SHIFT + ALT + DOWN = COPY LINE
# ALT + DOWN/UP = MOVE LINES
# CTRL + SHIFT + A = DELETES LINE
# CTRL + ~ = OPENS TERMINAL
#--------------------------------------------------------------------------------------------------------------------------------------------------------

# Create a new student record
@app.post("/students")
def create_student_record(student: Student):
    cursor = connection.cursor()
    cursor.execute("INSERT INTO Students VALUES(%s,%s,%s)",(student.id, student.name, student.course))
    connection.commit()
    cursor.close()
    return{
        "message" : "Student Record Created Successfully"
    }

# Replace an existing student record
@app.put("/students/{id}")
def replace_student_record(id:int, student: Student):
    cursor = connection.cursor()
    #id:int shows old value of id and student.id shows new value of id
    cursor.execute("UPDATE Students SET id=%s , name=%s,course=%s WHERE id=%s",(student.id, student.name, student.course , id)) 
    connection.commit()
    cursor.close()
    return{
        "message" : "Student Record Updated Successfully!"
    }

# Update Student Record
@app.patch("/students/{id}")
def update_student_record(id:int , student: Student):
    cursor = connection.cursor()
    if(student.id != None):
        cursor.execute("UPDATE Students SET id=%s WHERE id=%s",(student.id, id))
        connection.commit()
    if(student.name != None):
        cursor.execute("UPDATE Students SET name=%s WHERE id=%s",(student.name, id))
        connection.commit()
    if(student.course != None):
        cursor.execute("UPDATE Students SET course=%s WHERE id=%s",(student.course, id))
        connection.commit()
    cursor.close()
    return{
        "message" : "Student Record Updated Successfully!"
    }
    
# DELETE Student Record
@app.delete("/students/{id}")
def delete_student_record(id:int):
    cursor = connection.cursor()
    cursor.execute("DELETE FROM Students WHERE id=%s",(id,))  
    # there is , after id because it is a tuple and if there is only one value in tuple then we have to put , after that value
    connection.commit()
    cursor.close()  
    return{
        "message" : "Student Record Deleted Successfully!"
    }
# automatic documantation is something that automatically generates documentation for the API based on the code and the data models that are defined in the code.
# and it is available at /docs and /redoc endpoints of the API but you cannot try to access it directly.