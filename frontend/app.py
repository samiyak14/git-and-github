from flask import Flask, jsonify
import sys
import os

project_root=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

sys.path.append(project_root)

from Flask_and_MongoDB_Samiya.question_1.backend.test_data import students

app=Flask(__name__)

@app.route("/api")
def get_students():
    return jsonify(students)

if __name__ == '__main__':
    app.run(debug=True)