import pymysql

def get_db_connection():
    return pymysql.connect(
        host="localhost",
        user="root",
        password="Password",
        database="mysites",
        cursorclass=pymysql.cursors.DictCursor
    )
cnn=get_db_connection()
mycursor=cnn.cursor()
mycursor.execute("select * from sites where id=3")
cnn.commit()
myrecords=mycursor.fetchall()
for row in myrecords:
    print (row)
print("✅Connected to MySQL!")