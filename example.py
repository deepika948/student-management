import mysql.connector
conn=mysql.connector.connect(host='localhost',password='124003064',user='root')

if conn.is_connected():
                             print("connection established....")
                             
