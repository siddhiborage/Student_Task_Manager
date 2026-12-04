import mysql.connector

def get_db_connection():
    
    connection=mysql.connector.connect(
        
        host="gateway01.ap-southeast-1.prod.aws.tidbcloud.com",
        user="1EREdy9xpRWoQqi.root",
        password="PFjkrMzNQTOen2Qq",
        database="student_task_manager1",
        port = 4000
    )
    return connection