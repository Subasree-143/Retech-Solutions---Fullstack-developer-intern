from flask import jsonify
from database import get_connection

def register_routes(app):

    @app.route("/data", methods=["GET"])
    def get_data():
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM records")
        rows = cursor.fetchall()

        conn.close()

        data = [
            {"id": r[0], "name": r[1], "age": r[2], "salary": r[3]}
            for r in rows
        ]

        return jsonify(data)

    @app.route("/summary", methods=["GET"])
    def get_summary():
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("SELECT COUNT(*), AVG(salary) FROM records")
        result = cursor.fetchone()

        conn.close()

        return jsonify({
            "total_records": result[0],
            "average_salary": result[1]
        })