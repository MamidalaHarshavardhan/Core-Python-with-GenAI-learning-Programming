import oracledb

# Establish a connection to the Oracle database function call using oracledb.connect()
connection = oracledb.connect(
    user="your_username",
    password="your_password",
    dsn="your_dsn"
)

print(type(oraclebd.connect()))
# Create a cursor object
cursor = connection.cursor()

# Execute a simple query
cursor.execute("SELECT * FROM your_table")
for row in cursor:
    print(row)

# Close the cursor and connection
cursor.close()
connection.close()