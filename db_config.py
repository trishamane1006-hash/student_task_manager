import mysql.connector

def get_database_connection():
    
    connection = mysql.connector.connect(
        
        host = "gateway01.ap-southeast-1.prod.aws.tidbcloud.com",
        user = "3yRPz88Bx59GXro.root",
        password = "r4UrrCTnGjpuNkDs",
        database = "student_task_manager",
        port = 4000
    )

    return connection 
