import sqlite3

# Establish a connection to the SQLite database
connection = sqlite3.connect("employee.db")

# Create a cursor object
cursor = connection.cursor()

# Execute a simple query
cursor.execute("create table if not exists employees1 (id integer primary key, name text,dept text, salary real)")

with open("emp.csv","r") as file:
    for line in file:
        id, name, dept, salary = line.strip().split(",")
        cursor.execute("insert into employees1 (id, name, dept, salary) values (?, ?, ?, ?)", (id, name, dept, salary))

inp=input("Enter employee dept to search: ")
cursor.execute("select * from employees1 where dept=?", (inp,))

with open("result_log.log","a") as log_file:
    for record in cursor:
        id,name,dept,sal=record
        log_file.write(f"{name}:{dept}\n")
    print("Search results logged.")
connection.commit()
cursor.close()
connection.close()