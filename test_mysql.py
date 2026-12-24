# python test_mysql.py


from database.mysql_connection import test_connection

result = test_connection()

print("Connection Status:", result["success"])
print("Message:", result["message"])
