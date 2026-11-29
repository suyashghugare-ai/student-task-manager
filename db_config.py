import mysql.connector

# Function for Database connection
def get_database_connection():
    connection = mysql.connector.connect(
        host="gateway01.ap-southeast-1.prod.aws.tidbcloud.com",
        user="37MFTgaySfYVZ4t.root",
        password="abQekmoZBtpyacx8",
        database="student_task_manager",
        port=4000
    )
    return connection