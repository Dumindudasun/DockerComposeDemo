from flask import Flask
import os
import mysql.connector

app = Flask(__name__)

@app.route('/')
def home():
    try:
        db = mysql.connector.connect(
            host="db",
            user="root",
            password=os.environ.get("MYSQL_ROOT_PASSWORD"),
            database="testdb"
        )
        cursor = db.cursor()
        cursor.execute("SELECT 'Hello from Flask + MySQL!'")
        result = cursor.fetchone()
        return result[0]
    except Exception as e:
        return str(e)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
