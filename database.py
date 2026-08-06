import pymysql

def conectar():
    return pymysql.connect(
        host="localhost",
        user="root",
        password="Sicario0205@",
        database="crud_selenium",
        cursorclass=pymysql.cursors.DictCursor
    )